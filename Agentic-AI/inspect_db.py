
import sqlite3
from pathlib import Path
from tabulate import tabulate

DB_PATH = Path(__file__).resolve().parent / "conversation_memory.db"


def inspect_database():

    if not DB_PATH.exists():
        print("Database file not found.")
        return

    connection = sqlite3.connect(DB_PATH)

    try:
        cursor = connection.cursor()

        # Retrieve all tables
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'"
        )

        tables = cursor.fetchall()

        for (table_name,) in tables:

            print(f"\n========== TABLE: {table_name} ==========")

            # Display table structure
            cursor.execute(f'PRAGMA table_info("{table_name}")')

            print("\nTABLE STRUCTURE:")

            print(tabulate(
                cursor.fetchall(),
                headers=[
                    "Column ID",
                    "Column Name",
                    "Data Type",
                    "Not Null",
                    "Default",
                    "Primary Key"
                ],
                tablefmt="grid"
            ))

            # Display total records
            cursor.execute(f'SELECT COUNT(*) FROM "{table_name}"')

            print(f"\nTotal Records: {cursor.fetchone()[0]}")

            # Retrieve sample records
            cursor.execute(f'SELECT * FROM "{table_name}" LIMIT 5')

            columns = [
                column[0] for column in cursor.description
            ]

            rows = cursor.fetchall()

            # Keep binary and lengthy values readable
            formatted_rows = []

            for row in rows:
                formatted_rows.append([
                    f"<BLOB: {len(value)} bytes>"
                    if isinstance(value, bytes)
                    else str(value)[:80]
                    if value is not None
                    else "NULL"
                    for value in row
                ])

            print("\nSAMPLE DATA:")

            print(tabulate(
                formatted_rows,
                headers=columns,
                tablefmt="grid"
            ))

    finally:
        connection.close()


if __name__ == "__main__":
    inspect_database()
