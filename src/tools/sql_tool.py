import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_PATH = BASE_DIR / "data" / "database.db"

BLOCKED_KEYWORDS = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "TRUNCATE"]


def validate_sql(sql_query: str) -> tuple[bool, str]:
    query_upper = sql_query.upper()

    if not query_upper.strip().startswith("SELECT"):
        return False, "Only SELECT queries are allowed."

    for keyword in BLOCKED_KEYWORDS:
        if keyword in query_upper:
            return False, f"Blocked SQL keyword detected: {keyword}"

    return True, "SQL query is valid."


def execute_sql(sql_query: str):
    is_valid, message = validate_sql(sql_query)

    if not is_valid:
        return {"success": False, "error": message, "rows": []}

    try:
        connection = sqlite3.connect(DATABASE_PATH)
        cursor = connection.cursor()

        cursor.execute(sql_query)
        rows = cursor.fetchall()
        columns = [description[0] for description in cursor.description]

        connection.close()

        return {
            "success": True,
            "columns": columns,
            "rows": rows
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "rows": []
        }


if __name__ == "__main__":
    query = """
    SELECT category, COUNT(*) AS product_count
    FROM products
    GROUP BY category;
    """

    result = execute_sql(query)
    print(result)