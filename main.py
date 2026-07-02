from src.graph import run_agent


def main():
    print("=" * 60)
    print("Agentic AI Assistant")
    print("Type 'exit' to quit.")
    print("=" * 60)

    while True:
        question = input("\nYour question: ")

        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        try:
            answer = run_agent(question)

            print("\nAnswer:")
            print(answer)

        except Exception as e:
            print("\nAn error occurred:")
            print(e)


if __name__ == "__main__":
    main()