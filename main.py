from agents.math_agent import create_math_agent
from agents.search_agent import create_search_agent
from router.router import route_query

def main():
    print("🤖 Multi-Agent AI System (No API)")
    print("Type 'exit' to quit\n")

    math_agent = create_math_agent()
    search_agent = create_search_agent()

    while True:
        query = input("🧑 You: ")

        if query.lower() == "exit":
            print("👋 Goodbye!")
            break

        response = route_query(query, math_agent, search_agent)
        print(f"🤖 AI: {response}\n")


if __name__ == "__main__":
    main()