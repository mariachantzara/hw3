from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from src.tools.retrieval_tool import retrieve_context

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)


def rag_agent(query: str) -> str:
    context = retrieve_context(query)

    prompt = f"""
You are a Retrieval-Augmented Generation (RAG) assistant.

Your task is to answer the user's question using ONLY the retrieved context below.

Instructions:
- Provide a clear, complete, and well-structured answer.
- Summarize the important information instead of copying the text verbatim.
- If multiple pieces of information are available, combine them into a single coherent answer.
- Do NOT invent facts that are not present in the retrieved context.
- If the retrieved context does not contain enough information, reply exactly:
"I do not have enough information in the knowledge base to answer this."

Retrieved context:
{context}

Question:
{query}

Answer:
"""

    response = llm.invoke(prompt)
    return response.content


if __name__ == "__main__":
    question = "What is bounce rate?"
    answer = rag_agent(question)
    print(answer)