
import sqlite3
import random
from pathlib import Path

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_ROOT / "data" / "students.db"


# --------------------------------------------------
# SYNTHETIC DATA
# --------------------------------------------------

DEPARTMENTS = ["CSE", "ECE", "ME", "CE", "EEE"]


# Synthetic name pools paired with synthetic gender labels.
# These are arbitrary generator conventions, not real-world rules.

NAME_POOLS = {
    "Male": [
        "Aarav", "Aditya", "Arjun", "Ishaan", "Rahul",
        "Sanjay", "Vishal", "Nikhil", "Amal", "Kiran"
    ],
    "Female": [
        "Ananya", "Diya", "Meera", "Neha", "Riya",
        "Sneha", "Kavya", "Aditi", "Maya", "Tara"
    ],
    "Other": [
        "Alex", "Sam", "Robin", "Avery", "Jordan",
        "Casey", "Riley", "Morgan", "Taylor", "Sky"
    ]
}

LAST_NAMES = [
    "Sharma", "Nair", "Menon", "Patel", "Reddy",
    "Kumar", "Das", "Verma", "Iyer", "Thomas",
    "Singh", "Pillai", "Joshi", "Gupta", "Rao"
]

GENDERS = list(NAME_POOLS.keys())


# --------------------------------------------------
# GENERATE ONE STUDENT
# --------------------------------------------------


def generate_student(student_id, rng):
    """
    Generate one synthetic student record.

    The synthetic gender label and first name are
    selected from the same pool for consistency.
    """

    # Select a synthetic gender category.
    gender = rng.choice(GENDERS)

    # Select a first name from the matching pool.
    first_name = rng.choice(NAME_POOLS[gender])

    # Select a surname independently.
    last_name = rng.choice(LAST_NAMES)

    name = f"{first_name} {last_name}"

    # Select department and academic year.
    department = rng.choice(DEPARTMENTS)
    year = rng.randint(1, 4)

    # Generate CGPA within the permitted bounds.
    cgpa = round(
        max(0, min(10, rng.gauss(7.5, 1.2))),
        2
    )

    # Generate attendance within the permitted bounds.
    attendance_pct = round(
        max(0, min(100, rng.gauss(82, 12))),
        2
    )

    # Backlog distribution varies with academic year.
    backlog_weights = {
        1: [80, 15, 4, 1, 0],
        2: [70, 20, 7, 2, 1],
        3: [60, 23, 10, 5, 2],
        4: [50, 25, 13, 7, 5]
    }

    backlogs = rng.choices(
        population=[0, 1, 2, 3, 4],
        weights=backlog_weights[year],
        k=1
    )[0]

    return (
        student_id,
        name,
        department,
        year,
        cgpa,
        gender,
        attendance_pct,
        backlogs
    )


# --------------------------------------------------
# SEED DATABASE
# --------------------------------------------------

def seed_data(n=300, seed=42):
    """
    Insert n synthetic students into the database.

    Running this function with the same seed and n
    replaces the existing records with the same
    generated dataset.
    """

    # Dedicated random generator.
    rng = random.Random(seed)

    # Generate all student records.
    students = [
        generate_student(student_id, rng)
        for student_id in range(100001, 100001 + n)
    ]

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.cursor()

        # Remove previous seed data so rerunning
        # the script doesn't duplicate records.
        cursor.execute("DELETE FROM students")

        # Insert all rows using parameterized SQL.
        cursor.executemany(
            """
            INSERT INTO students (
                student_id,
                name,
                department,
                year,
                cgpa,
                gender,
                attendance_pct,
                backlogs
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            students
        )

        # Commit all insertions together.
        connection.commit()

        print(f"Successfully inserted {n} students.")

    except Exception:
        # Roll back changes if insertion fails.
        connection.rollback()
        raise

    finally:
        connection.close()


# --------------------------------------------------
# ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    seed_data(n=300, seed=42)
