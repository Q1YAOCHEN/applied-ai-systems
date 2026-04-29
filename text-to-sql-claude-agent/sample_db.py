import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).with_name("sample_store.db")


SCHEMA = """
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE order_items (
    order_item_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);
"""


CUSTOMERS = [
    (1, "Ava Chen", "Boston"),
    (2, "Noah Smith", "Cambridge"),
    (3, "Mia Johnson", "New York"),
    (4, "Ethan Brown", "Boston"),
]

PRODUCTS = [
    (1, "Wireless Mouse", "Electronics", 25.0),
    (2, "Mechanical Keyboard", "Electronics", 85.0),
    (3, "Desk Lamp", "Home", 35.0),
    (4, "Notebook", "Office", 8.0),
    (5, "USB-C Hub", "Electronics", 45.0),
    (6, "Standing Desk Mat", "Office", 55.0),
]

ORDERS = [
    (1, 1, "2026-03-02", "completed"),
    (2, 1, "2026-03-15", "completed"),
    (3, 2, "2026-03-20", "cancelled"),
    (4, 2, "2026-04-01", "completed"),
    (5, 3, "2026-04-05", "completed"),
    (6, 4, "2026-03-25", "completed"),
]

ORDER_ITEMS = [
    (1, 1, 1, 2),
    (2, 1, 4, 5),
    (3, 2, 2, 1),
    (4, 3, 3, 1),
    (5, 4, 5, 3),
    (6, 5, 2, 1),
    (7, 5, 3, 2),
    (8, 6, 1, 1),
    (9, 6, 5, 1),
]


def create_database(db_path: Path = DB_PATH) -> None:
    with sqlite3.connect(db_path) as conn:
        conn.executescript(SCHEMA)
        conn.executemany("INSERT INTO customers VALUES (?, ?, ?)", CUSTOMERS)
        conn.executemany("INSERT INTO products VALUES (?, ?, ?, ?)", PRODUCTS)
        conn.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", ORDERS)
        conn.executemany("INSERT INTO order_items VALUES (?, ?, ?, ?)", ORDER_ITEMS)
        conn.commit()


if __name__ == "__main__":
    create_database()
    print(f"Created sample database at {DB_PATH}")
