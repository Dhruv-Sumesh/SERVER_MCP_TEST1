
import sqlite3
import pytest
from pathlib import Path

from student_mcp import db

@pytest.fixture
def test_database(tmp_path, monkeypatch):
    """
    Creates a temporary database for every test.
    """

    database_path = tmp_path / "test_students.db"

    # Load the actual project schema
    schema_path = Path(__file__).resolve().parents[1] / "data" / "schema.sql"

    connection = sqlite3.connect(database_path)

    with open(schema_path, "r") as file:
        connection.executescript(file.read())

    # Insert predictable synthetic test records
    students = [
        (1, "Alice", "CSE", 3, 8.5, "F", 90.0, 0),
        (2, "Bob", "CSE", 3, 7.0, "M", 85.0, 1),
        (3, "Charlie", "ECE", 2, 9.2, "M", 95.0, 0),
        (4, "David", "CE", 3, 6.0, "M", 75.0, 2),
        (5, "Eva", "CSE", 2, 9.8, "F", 98.0, 0)
    ]

    connection.executemany(
        """
        INSERT INTO students
        (student_id, name, department, year,
         cgpa, gender, attendance_pct, backlogs)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        students
    )

    connection.commit()
    connection.close()

    # Redirect db.py to the temporary database
    monkeypatch.setattr(db, "DATABASE_PATH", database_path)

    return database_path


# ---------------------------------
# TEST 1: Department list
# ---------------------------------

def test_list_departments():
    assert db.list_departments() == [
        "CSE", "ECE", "ME", "CE", "EEE"
    ]


# ---------------------------------
# TEST 2: Input validation
# ---------------------------------

def test_valid_department():
    assert db.validate_filters("cse", 3) == ("CSE", 3)


def test_invalid_department():
    with pytest.raises(ValueError):
        db.validate_filters("INVALID", 3)


def test_invalid_year():
    with pytest.raises(ValueError):
        db.validate_filters("CSE", 5)


def test_boolean_year_rejected():
    with pytest.raises(ValueError):
        db.validate_filters(year=True)


# ---------------------------------
# TEST 3: WHERE clause generation
# ---------------------------------

def test_build_where():
    where, params = db._build_where("CSE", 3)

    assert where == " WHERE department = ? AND year = ?"
    assert params == ("CSE", 3)


# ---------------------------------
# TEST 4: Student count
# ---------------------------------

def test_count_all_students(test_database):
    assert db.count_students()["count"] == 5


def test_count_filtered_students(test_database):
    assert db.count_students("CSE", 3)["count"] == 2


# ---------------------------------
# TEST 5: Average CGPA
# ---------------------------------

def test_average_cgpa(test_database):
    result = db.average_cgpa("CSE", 3)

    assert result["average_cgpa"] == 7.75


# ---------------------------------
# TEST 6: Get individual student
# ---------------------------------

def test_get_student(test_database):
    student = db.get_student(1)

    assert student["name"] == "Alice"


def test_nonexistent_student(test_database):
    assert db.get_student(999) is None


# ---------------------------------
# TEST 7: Students by year
# ---------------------------------

def test_students_by_year(test_database):
    students = db.students_by_year(3)

    assert len(students) == 3


# ---------------------------------
# TEST 8: CGPA histogram
# ---------------------------------

def test_cgpa_histogram(test_database):
    result = db.cgpa_histogram(
        bins=5,
        department="CSE",
        year=3
    )

    assert result["total_students"] == 2

    counts = [item["count"] for item in result["bins"]]

    assert counts == [0, 0, 0, 1, 1]


# ---------------------------------
# TEST 9: SQL injection resistance
# ---------------------------------

def test_sql_injection(test_database):
    with pytest.raises(ValueError):
        db.count_students("CSE'; DROP TABLE students;--")

    # Verify the database still works
    assert db.count_students()["count"] == 5


# ---------------------------------
# TEST 10: Read-only database
# ---------------------------------

def test_read_only_connection(test_database):
    connection = db.get_connection()

    try:
        with pytest.raises(sqlite3.OperationalError):
            connection.execute(
                "DELETE FROM students WHERE student_id = 1"
            )
    finally:
        connection.close()

    assert db.count_students()["count"] == 5
