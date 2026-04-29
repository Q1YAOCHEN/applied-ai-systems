import json
from pathlib import Path

from claude_text_to_sql_agent import answer_question
from sample_db import create_database


ROOT = Path(__file__).parent
QUESTIONS_PATH = ROOT / "sample_questions.json"
RESULTS_PATH = ROOT / "claude_eval_results.json"


def main() -> None:
    create_database()

    questions = json.loads(QUESTIONS_PATH.read_text(encoding="utf-8"))
    results = []

    for item in questions:
        result = answer_question(item["question"])
        results.append(
            {
                "question": result.question,
                "expected_intent": item["expected_intent"],
                "sql": result.sql,
                "valid_sql": result.is_valid,
                "row_count": len(result.rows),
                "rows": result.rows,
                "error": result.error,
            }
        )

    valid_count = sum(1 for item in results if item["valid_sql"])
    summary = {
        "n_questions": len(results),
        "valid_sql_count": valid_count,
        "valid_sql_rate": valid_count / len(results) if results else 0,
        "results": results,
    }

    RESULTS_PATH.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
