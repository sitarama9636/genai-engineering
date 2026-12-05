
import logging

from langchain_core.messages import AIMessage, ToolMessage
from langgraph.errors import GraphRecursionError

from agent import build_agent


# 1. Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


# 2. Memory selection menu
def select_memory_mode():

    memory_options = {
        "1": "none",
        "2": "temporary",
        "3": "persistent"
    }

    while True:

        print("\n========== MEMORY CONFIGURATION ==========")
        print("1. No Memory")
        print("2. Temporary Memory (RAM)")
        print("3. Persistent Memory (SQLite)")

        choice = input("\nSelect memory mode (1/2/3): ").strip()

        if choice in memory_options:
            return memory_options[choice]

        print("Invalid selection. Please try again.")


# 3. Execute agent
def run_agent(agent, question: str, memory_mode: str):

    try:

        config = {
            "recursion_limit": 50
        }

        previous_messages = []

        # Enable conversation state only when memory is active
        if memory_mode != "none":

            config["configurable"] = {
                "thread_id": "calculator-session-001"
            }

            previous_messages = agent.get_state(config).values.get(
                "messages", []
            )

        # Execute the agent
        response = agent.invoke(
            {
                "messages": [
                    {"role": "user", "content": question}
                ]
            },
            config=config
        )

        print("\n========== AGENT EXECUTION ==========")

        # Display only current execution messages
        for message in response["messages"][len(previous_messages):]:

            if isinstance(message, AIMessage):

                for tool_call in message.tool_calls:
                    print(f"\nTool Selected: {tool_call['name']}")
                    print(f"Arguments: {tool_call['args']}")

            elif isinstance(message, ToolMessage):
                print(f"Tool Result: {message.content}")

        print("\n========== FINAL RESPONSE ==========")
        print(response["messages"][-1].text)

    except GraphRecursionError:
        print("Agent exceeded the execution limit.")

    except Exception:
        logger.exception("Agent execution failed")
        print("Unable to complete the calculation.")


# 4. Main application
def main():

    print("Calculator AI Agent")

    # Select memory mode
    memory_mode = select_memory_mode()

    # Initialize agent with selected memory
    try:
        agent = build_agent(memory_mode)

    except ModuleNotFoundError as exc:

        if (
            memory_mode == "persistent"
            and exc.name == "langgraph.checkpoint.sqlite"
        ):
            print("\nSQLite checkpoint package is not installed.")
            print("Run: uv add langgraph-checkpoint-sqlite")
            return

        logger.exception("Required dependency is missing")
        return

    except Exception:
        logger.exception("Agent initialization failed")
        return

    print(f"\nActive Memory Mode: {memory_mode.upper()}")
    print("Type 'exit' to stop.")

    # Start conversation
    try:

        while True:

            question = input("\nEnter your question: ").strip()

            if question.lower() == "exit":
                print("Agent stopped.")
                break

            if not question:
                continue

            run_agent(agent, question, memory_mode)

    finally:

        # Close SQLite connection when application stops
        if memory_mode == "persistent":
            agent.checkpointer.conn.close()


if __name__ == "__main__":
    main()
