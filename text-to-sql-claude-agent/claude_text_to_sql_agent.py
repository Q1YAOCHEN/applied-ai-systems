import argparse
import os
import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from anthropic import Anthropic


DB_PATH = Path(__file__).with_name("sample_store.db")

SCHEMA_CONTEXT = """
Database schema:

customers(customer_id INTEGER PRIMARY KEY, name TEXT, city TEXT)
products(product_id INTEGER PRIMARY KEY, product_name TEXT, category TEXT, price REAL)
orders(order_id INTEGER PRIMARY KEY, customer_id INTEGER, order_date TEXT, status TEXT)
order_items(order_item_id INTEGER PRIMARY KEY, order_id INTEGER, product_id INTEGER, quantity INTEGER)

Relationships:
- orders.customer_id references customers.customer_id
- order_items.order_id references orders.order_id
- order_items.product_id references products.product_id

Revenue should be computed as products.price * order_items.quantity.
Only completed orders should count when a question asks about purchases, spending, or revenue.
"""

SYSTEM_PROMPT = """
You are a careful Text-to-SQL agent. Generate one SQLite SELECT query for the user's question.

Rules:
- Return SQL only. Do not include markdown, explanation, or code fences.
- Use only the tables and columns in the schema.
- Use read-only SELECT statements.
- Do not modify data.
- Prefer clear aliases when aggregating.
- If the question cannot be answered from the schema, return: SELECT 'UNANSWERABLE' AS error;
"""

BLOCKED_KEYWORDS = {
    "insert",
    "update",
    "delete",
    "drop",
    "alter",
    "create",
    "replace",
    "truncate",
    "attach",
    "detach",
    "pragma",
}


@dataclass
class AgentResult:
    question: str
    sql: str
    is_valid: bool
    rows: list[tuple[Any, ...]]
    error: str | None = None


def clean_sql(text: str) -> str:
    sql = text.strip()
    sql = re.sub(r"^```sql\s*", "", sql, flags=re.IGNORECASE)
    sql = re.sub(r"^```\s*", "", sql)
    sql = re.sub(r"\s*```$", "", sql)
    return sql.strip()


def validate_read_only_sql(sql: str) -> tuple[bool, str | None]:
    normalized = sql.strip().lower()

    if not normalized.startswith("select"):
        return False, "Only SELECT statements are allowed."

    if ";" in normalized.rstrip(";"):
        return False, "Multiple SQL statements are not allowed."

    tokens = set(re.findall(r"[a-z_]+", normalized))
    blocked = sorted(tokens & BLOCKED_KEYWORDS)
    if blocked:
        return False, f"Blocked SQL keyword(s): {', '.join(blocked)}"

    return True, None


def generate_sql(question: str, model: str = "claude-3-5-haiku-latest") -> str:
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY is not set.")

    client = Anthropic(api_key=api_key)
    response = client.messages.create(
        model=model,
        max_tokens=512,
        temperature=0,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"{SCHEMA_CONTEXT}\n\nQuestion: {question}",
            }
        ],
    )
    return clean_sql(response.content[0].text)


def execute_sql(sql: str, db_path: Path = DB_PATH) -> list[tuple[Any, ...]]:
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute(sql)
        return cursor.fetchall()


def answer_question(question: str, db_path: Path = DB_PATH) -> AgentResult:
    sql = generate_sql(question)
    is_valid, validation_error = validate_read_only_sql(sql)
    if not is_valid:
        return AgentResult(question=question, sql=sql, is_valid=False, rows=[], error=validation_error)

    try:
        rows = execute_sql(sql, db_path=db_path)
    except sqlite3.Error as exc:
        return AgentResult(question=question, sql=sql, is_valid=False, rows=[], error=str(exc))

    return AgentResult(question=question, sql=sql, is_valid=True, rows=rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a Claude Text-to-SQL query against the sample database.")
    parser.add_argument("question", help="Natural-language database question")
    args = parser.parse_args()

    result = answer_question(args.question)
    print("Question:", result.question)
    print("SQL:", result.sql)
    print("Valid:", result.is_valid)
    if result.error:
        print("Error:", result.error)
    else:
        print("Rows:")
        for row in result.rows:
            print(row)


if __name__ == "__main__":
    main()
