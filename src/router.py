from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)


def route_question(question: str) -> str:
    prompt = f"""
You are an intent router for a multi-agent AI system.

Classify the user's question into exactly one of these labels:

search = questions that need current or external web information
rag = conceptual or factual questions about e-commerce concepts from the knowledge base
sql = questions that require querying the e-commerce SQLite database
general = greetings, small talk, or questions that do not need a tool

Examples:
"What is bounce rate?" -> rag
"What is customer retention?" -> rag
"How many customers are in the database?" -> sql
"Which product category has the highest revenue?" -> sql
"What are the latest AI news?" -> search
"Latest e-commerce trends in 2026" -> search
"Hello" -> general

User question:
{question}

Return only one label: search, rag, sql, or general.
"""

    response = llm.invoke(prompt)
    route = response.content.strip().lower()

    if route not in ["search", "rag", "sql", "general"]:
        return "general"

    return route


if __name__ == "__main__":
    test_questions = [
        "What is bounce rate?",
        "How many customers are in the database?"
    ]

    for q in test_questions:
        print(q, "->", route_question(q))