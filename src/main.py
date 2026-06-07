"""Entry point for hosted-customer-support-1."""

import asyncio
from dotenv import load_dotenv

load_dotenv()

from .agent_runtime import run_agent


def main() -> None:
    print("Starting hosted-customer-support-1... Type 'exit' to quit.")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("exit", "quit"):
            break
        response = asyncio.run(run_agent(user_input))
        print(f"Agent: {response}")


if __name__ == "__main__":
    main()
