
import sqlite3
from pathlib import Path

# Determine the root directory of the project.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Paths to the schema and database.
SCHEMA_PATH = PROJECT_ROOT / "data" / "schema.sql"
DATABASE_PATH = PROJECT_ROOT / "data" / "students.db"


def create_database():
    # Read the SQL instructions from schema.sql.
    schema = SCHEMA_PATH.read_text(encoding="utf-8")

    # Connect to the database.
    # If students.db doesn't exist, SQLite creates it.
    connection = sqlite3.connect(DATABASE_PATH)

    try:
        # Execute the table and index creation statements.
        connection.executescript(schema)

        # Save the changes.
        connection.commit()

        print("Database and schema created successfully!")

    finally:
        # Close the connection even if something goes wrong.
        connection.close()


if __name__ == "__main__":
    create_database()
