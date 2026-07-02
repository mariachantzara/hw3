import random
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "database.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"

random.seed(42)


def create_database():
    if DATABASE_PATH.exists():
        DATABASE_PATH.unlink()

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        cursor.executescript(f.read())

    customers = [
        (1, "Alice Johnson", "Europe", "Returning Visitor"),
        (2, "Bob Smith", "North America", "New Visitor"),
        (3, "Maria Garcia", "Europe", "Returning Visitor"),
        (4, "David Brown", "Asia", "New Visitor"),
        (5, "Emma Wilson", "Europe", "Returning Visitor"),
        (6, "James Miller", "North America", "Returning Visitor"),
        (7, "Sophia Davis", "Asia", "New Visitor"),
        (8, "Liam Martinez", "Europe", "Returning Visitor"),
        (9, "Olivia Anderson", "North America", "New Visitor"),
        (10, "Noah Thomas", "Asia", "Returning Visitor"),
        (11, "Isabella Moore", "Europe", "Returning Visitor"),
        (12, "Lucas Taylor", "North America", "New Visitor"),
        (13, "Mia Martin", "Asia", "Returning Visitor"),
        (14, "Ethan Lee", "Europe", "New Visitor"),
        (15, "Ava White", "North America", "Returning Visitor"),
        (16, "Henry Harris", "Asia", "New Visitor"),
        (17, "Charlotte Clark", "Europe", "Returning Visitor"),
        (18, "Daniel Lewis", "North America", "Returning Visitor"),
        (19, "Amelia Walker", "Asia", "New Visitor"),
        (20, "Benjamin Hall", "Europe", "Returning Visitor"),
    ]

    products = [
        (1, "Wireless Mouse", "Electronics", 24.99),
        (2, "Bluetooth Headphones", "Electronics", 79.99),
        (3, "Laptop Stand", "Electronics", 39.99),
        (4, "Notebook Set", "Books", 14.99),
        (5, "Data Science Book", "Books", 49.99),
        (6, "Cotton T-Shirt", "Clothing", 19.99),
        (7, "Running Shoes", "Sports", 89.99),
        (8, "Yoga Mat", "Sports", 29.99),
        (9, "Coffee Mug", "Home", 12.99),
        (10, "Desk Lamp", "Home", 34.99),
        (11, "Backpack", "Accessories", 44.99),
        (12, "Phone Case", "Accessories", 15.99),
        (13, "Smart Watch", "Electronics", 129.99),
        (14, "Cookbook", "Books", 24.99),
        (15, "Water Bottle", "Sports", 18.99),
    ]

    cursor.executemany(
        "INSERT INTO customers VALUES (?, ?, ?, ?);",
        customers
    )

    cursor.executemany(
        "INSERT INTO products VALUES (?, ?, ?, ?);",
        products
    )

    orders = []
    order_items = []

    order_id = 1
    item_id = 1

    months = ["2026-01", "2026-02", "2026-03", "2026-04", "2026-05", "2026-06"]

    product_prices = {product[0]: product[3] for product in products}

    for _ in range(40):
        customer_id = random.randint(1, len(customers))
        month = random.choice(months)
        day = random.randint(1, 28)
        order_date = f"{month}-{day:02d}"

        number_of_items = random.randint(1, 4)
        selected_products = random.sample(products, number_of_items)

        revenue = 0

        for product in selected_products:
            product_id = product[0]
            quantity = random.randint(1, 3)
            revenue += product_prices[product_id] * quantity

            order_items.append(
                (item_id, order_id, product_id, quantity)
            )
            item_id += 1

        orders.append(
            (order_id, customer_id, order_date, round(revenue, 2))
        )

        order_id += 1

    cursor.executemany(
        "INSERT INTO orders VALUES (?, ?, ?, ?);",
        orders
    )

    cursor.executemany(
        "INSERT INTO order_items VALUES (?, ?, ?, ?);",
        order_items
    )

    connection.commit()
    connection.close()

    print("Database created successfully!")
    print(f"Customers: {len(customers)}")
    print(f"Products: {len(products)}")
    print(f"Orders: {len(orders)}")
    print(f"Order items: {len(order_items)}")
    print(f"Location: {DATABASE_PATH}")


if __name__ == "__main__":
    create_database()