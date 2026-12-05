from pathlib import Path
import sqlite3

from langgraph.checkpoint.memory import InMemorySaver


# Database path relative to the project directory
DB_PATH = Path(__file__).resolve().parent / "conversation_memory.db"


def create_memory(mode: str):
    """Initialize memory based on the selected mode."""

    if mode == "none":
        return None

    elif mode == "temporary":
        return InMemorySaver()

    elif mode == "persistent":

        from langgraph.checkpoint.sqlite import SqliteSaver

        connection = sqlite3.connect(
            DB_PATH,
            check_same_thread=False
        )

        return SqliteSaver(connection)

    else:
        raise ValueError(f"Invalid memory mode: {mode}")