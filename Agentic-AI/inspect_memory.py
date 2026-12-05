
from pathlib import Path

from langgraph.checkpoint.sqlite import SqliteSaver
from tabulate import tabulate


DB_PATH = Path(__file__).resolve().parent / "conversation_memory.db"

THREAD_ID = "calculator-session-001"


def inspect_memory():

    if not DB_PATH.exists():
        print("Database file not found.")
        return

    config = {
        "configurable": {
            "thread_id": THREAD_ID
        }
    }

    with SqliteSaver.from_conn_string(str(DB_PATH)) as memory:

        # Retrieve latest checkpoint
        checkpoint = memory.get(config)

        if checkpoint is None:
            print("No conversation history found.")
            return

        # Extract conversation messages
        messages = checkpoint.get(
            "channel_values", {}
        ).get("messages", [])

        rows = []

        for index, message in enumerate(messages, start=1):

            rows.append([
                index,
                message.type,
                message.content,
                getattr(message, "tool_calls", []) or ""
            ])

        print(f"\nThread ID: {THREAD_ID}")
        print(f"Total Messages: {len(messages)}")

        print(tabulate(
            rows,
            headers=["No.", "Role", "Message", "Tool Calls"],
            tablefmt="grid",
            maxcolwidths=[5, 10, 65, 45]
        ))


if __name__ == "__main__":
    inspect_memory()
