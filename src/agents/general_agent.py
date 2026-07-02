from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)


def general_agent(question: str) -> str:
    """
    Answers general questions without using any external tools.
    """

    response = llm.invoke(question)
    return response.content


if __name__ == "__main__":
    question = "Explain what LangGraph is."
    answer = general_agent(question)
    print(answer)