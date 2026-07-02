from dotenv import load_dotenv
from langchain_community.tools.tavily_search import TavilySearchResults

load_dotenv()


def get_search_tool():
    return TavilySearchResults(
        max_results=5,
        include_answer=False,
        include_raw_content=False,
    )


if __name__ == "__main__":
    tool = get_search_tool()
    results = tool.invoke({"query": "latest developments in quantum computing"})
    print(results)