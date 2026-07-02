from pathlib import Path
from typing import TypedDict

from langgraph.graph import StateGraph, END

from src.router import route_question
from src.agents.rag_agent import rag_agent
from src.agents.sql_agent import sql_agent
from src.agents.search_agent import search_agent
from src.agents.general_agent import general_agent


class AgentState(TypedDict):
    question: str
    route: str
    answer: str


def router_node(state: AgentState) -> AgentState:
    question = state["question"]
    route = route_question(question)

    return {
        "question": question,
        "route": route,
        "answer": state.get("answer", "")
    }


def rag_node(state: AgentState) -> AgentState:
    answer = rag_agent(state["question"])

    return {
        "question": state["question"],
        "route": state["route"],
        "answer": answer
    }


def sql_node(state: AgentState) -> AgentState:
    answer = sql_agent(state["question"])

    return {
        "question": state["question"],
        "route": state["route"],
        "answer": answer
    }


def search_node(state: AgentState) -> AgentState:
    answer = search_agent(state["question"])

    return {
        "question": state["question"],
        "route": state["route"],
        "answer": answer
    }


def general_node(state: AgentState) -> AgentState:
    answer = general_agent(state["question"])

    return {
        "question": state["question"],
        "route": state["route"],
        "answer": answer
    }


def choose_route(state: AgentState) -> str:
    route = state["route"]

    if route == "rag":
        return "rag"

    if route == "sql":
        return "sql"

    if route == "search":
        return "search"

    return "general"


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("router", router_node)
    graph.add_node("rag", rag_node)
    graph.add_node("sql", sql_node)
    graph.add_node("search", search_node)
    graph.add_node("general", general_node)

    graph.set_entry_point("router")

    graph.add_conditional_edges(
        "router",
        choose_route,
        {
            "rag": "rag",
            "sql": "sql",
            "search": "search",
            "general": "general"
        }
    )

    graph.add_edge("rag", END)
    graph.add_edge("sql", END)
    graph.add_edge("search", END)
    graph.add_edge("general", END)

    return graph.compile()


app = build_graph()


def save_graph_visualisation():
    results_dir = Path("results")
    results_dir.mkdir(exist_ok=True)

    graph_png = app.get_graph().draw_mermaid_png()

    with open(results_dir / "graph.png", "wb") as f:
        f.write(graph_png)

    print("Graph visualisation saved to results/graph.png")


def run_agent(question: str) -> str:
    result = app.invoke({
        "question": question,
        "route": "",
        "answer": ""
    })

    return result["answer"]


if __name__ == "__main__":
    save_graph_visualisation()

    test_questions = [
        "What is bounce rate?",
        "How many customers are in the database?",
        "What are the latest AI news?",
        "Hello, how are you?"
    ]

    for question in test_questions:
        print("\nQuestion:")
        print(question)

        answer = run_agent(question)

        print("\nAnswer:")
        print(answer)
        print("-" * 80)