from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from src.tools.search_tool import get_search_tool

load_dotenv()


def search_agent(query: str) -> str:
    tool = get_search_tool()
    results = tool.invoke({"query": query})

    if not results:
        return "I could not find useful search results for this question."

    formatted_results = ""

    for i, result in enumerate(results, start=1):
        title = result.get("title", "No title")
        url = result.get("url", "No URL")
        content = result.get("content", "No snippet available")

        formatted_results += f"""
Source {i}
Title: {title}
URL: {url}
Snippet: {content}
"""

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0
    )

    prompt = f"""
You are a web search agent.

Answer the user's question using ONLY the search results below.
If the results are not useful or relevant, say that you could not find reliable information.
Include source references with the title and URL.

User question:
{query}

Search results:
{formatted_results}
"""

    response = llm.invoke(prompt)
    return response.content


if __name__ == "__main__":
    query = "What are the latest developments in quantum computing?"
    response = search_agent(query)
    print(response)