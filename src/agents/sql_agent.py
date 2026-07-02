from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from src.tools.sql_tool import execute_sql

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

DATABASE_SCHEMA = """
Tables:

customers(
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    region TEXT,
    visitor_type TEXT
)

products(
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    category TEXT,
    price REAL
)

orders(
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT,
    revenue REAL
)

order_items(
    item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER
)

Relationships:
orders.customer_id -> customers.customer_id
order_items.order_id -> orders.order_id
order_items.product_id -> products.product_id
"""


def generate_sql(question: str) -> str:
    prompt = f"""
You are a Text-to-SQL assistant.

Convert the user's question into a SQLite SELECT query.

Rules:
- Return ONLY the SQL query.
- The query MUST start with SELECT.
- Use only the tables and columns listed below.
- Do not include explanations.
- Do not use DROP, DELETE, UPDATE, INSERT, ALTER, CREATE or TRUNCATE.
- If the question cannot be answered from the schema, return exactly:

SELECT 'Question cannot be answered from the available tables.' AS message;

Database schema:
{DATABASE_SCHEMA}

User question:
{question}
"""

    response = llm.invoke(prompt)
    sql_query = response.content.strip()

    # Remove markdown if Gemini returns it
    sql_query = (
        sql_query
        .replace("```sqlite", "")
        .replace("```sql", "")
        .replace("```", "")
        .strip()
    )

    # Sometimes Gemini writes extra text before SELECT.
    if "SELECT" in sql_query.upper():
        index = sql_query.upper().find("SELECT")
        sql_query = sql_query[index:]

    return sql_query


def sql_agent(question: str) -> str:

    sql_query = generate_sql(question)

    print("\nGenerated SQL:")
    print(sql_query)

    result = execute_sql(sql_query)

    if not result["success"]:
        return (
            f"SQL Error:\n{result['error']}\n\n"
            f"Generated SQL:\n{sql_query}"
        )

    explanation_prompt = f"""
You are a data analysis assistant.

The user asked:
{question}

The SQL query executed was:

{sql_query}

The query returned these columns:

{result["columns"]}

The query returned these rows:

{result["rows"]}

Provide a clear and concise explanation of the results.
"""

    response = llm.invoke(explanation_prompt)

    return response.content


if __name__ == "__main__":

    question = "How many customers are in the database?"

    answer = sql_agent(question)

    print("\nFinal Answer:\n")
    print(answer)