
from backend.app.agents.support_agent import run_support_agent


def main():
    session_id = "customer_001"

    response1 = run_support_agent(
        "My name is Rahul.",
        session_id
    )

    print("\nResponse 1:")
    print(response1)

    response2 = run_support_agent(
        "What is my name?",
        session_id
    )

    print("\nResponse 2:")
    print(response2)


if __name__ == "__main__":
    main()
