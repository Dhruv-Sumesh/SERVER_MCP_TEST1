
from mcp.server import MCPServer

from student_mcp import db


# --------------------------------------------------
# MCP SERVER INITIALIZATION
# --------------------------------------------------

mcp = MCPServer("Student Database")


# --------------------------------------------------
# TOOL 1: LIST DEPARTMENTS
# --------------------------------------------------

@mcp.tool()
def list_departments() -> list[str]:
    """
    Returns the list of all available departments.
    """

    return db.list_departments()


# --------------------------------------------------
# TOOL 2: COUNT STUDENTS
# --------------------------------------------------

@mcp.tool()
def count_students(
    department: str | None = None,
    year: int | None = None
) -> dict:
    """
    Counts students in the database.

    Optional filters:
    - department: CSE, ECE, ME, CE or EEE
    - year: Academic year between 1 and 4
    """

    return db.count_students(department, year)


# --------------------------------------------------
# TOOL 3: AVERAGE CGPA
# --------------------------------------------------

@mcp.tool()
def average_cgpa(
    department: str | None = None,
    year: int | None = None
) -> dict:
    """
    Calculates the average CGPA.

    Can filter by department and academic year.
    """

    return db.average_cgpa(department, year)


# --------------------------------------------------
# TOOL 4: DEPARTMENT STATISTICS
# --------------------------------------------------

@mcp.tool()
def department_stats() -> list[dict]:
    """
    Returns student count, average CGPA,
    minimum CGPA and maximum CGPA for each department.
    """

    return db.department_stats()


# --------------------------------------------------
# TOOL 5: STUDENTS BY YEAR
# --------------------------------------------------

@mcp.tool()
def students_by_year(year: int) -> list[dict]:
    """
    Returns all students belonging to a particular
    academic year.

    Valid years: 1, 2, 3, 4.
    """

    return db.students_by_year(year)


# --------------------------------------------------
# TOOL 6: GET INDIVIDUAL STUDENT
# --------------------------------------------------

@mcp.tool()
def get_student(student_id: int) -> dict | None:
    """
    Retrieves student information using student ID.
    Returns None if the student does not exist.
    """

    return db.get_student(student_id)


# --------------------------------------------------
# TOOL 7: CGPA HISTOGRAM
# --------------------------------------------------

@mcp.tool()
def cgpa_histogram(
    bins: int = 10,
    department: str | None = None,
    year: int | None = None
) -> dict:
    """
    Generates a CGPA distribution histogram.

    Parameters:
    - bins: Number of histogram intervals (1-100).
    - department: Optional department filter.
    - year: Optional academic year filter.
    """

    return db.cgpa_histogram(bins, department, year)
