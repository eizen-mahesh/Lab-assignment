"""Ten SKU-store rows. Small on purpose: you can check every number by hand."""
import pathlib
import sqlite3

DB = pathlib.Path(__file__).with_name("promo.db")

ROWS = [
    # sku,        store,     unit_cost, list_price, on_hand, weekly_units
    ("49011038", "Denver",   2.10, 3.49, 480, 60),
    ("49011038", "Phoenix",  2.10, 3.49,  90, 60),
    ("51200477", "Denver",   1.05, 1.99, 300, 40),
    ("51200477", "Seattle",  1.05, 1.99, 110, 40),
    ("60031122", "Denver",   4.40, 6.99, 210, 30),
    ("60031122", "Phoenix",  4.40, 6.99, 150, 30),
    ("70455901", "Seattle",  0.80, 1.29, 640, 80),
    ("70455901", "Denver",   0.80, 1.29, 260, 80),
    ("81200345", "Phoenix",  3.15, 4.99, 400, 50),
    ("81200345", "Seattle",  3.15, 4.99,  95, 50),
]


def main() -> None:
    DB.unlink(missing_ok=True)
    with sqlite3.connect(DB) as cx:
        cx.execute("""CREATE TABLE items (
            sku TEXT, store TEXT, unit_cost REAL, list_price REAL,
            units_on_hand INTEGER, weekly_units REAL,
            PRIMARY KEY (sku, store))""")
        cx.executemany("INSERT INTO items VALUES (?,?,?,?,?,?)", ROWS)
    print("wrote", DB, "-", len(ROWS), "rows")


if __name__ == "__main__":
    main()
