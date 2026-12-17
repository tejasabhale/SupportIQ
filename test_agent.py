
from backend.app.agents.support_agent import run_support_agent


def main():
    response = run_support_agent(
        "Where is my order ORD001?"
    )

    print("\nSupportIQ Response:")
    print(response)


if __name__ == "__main__":
    main()
