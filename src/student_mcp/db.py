
import sqlite3
from pathlib import Path
from contextlib import closing

PROJECT_ROOT=Path(__file__).resolve().parents[2]
DATABASE_PATH=PROJECT_ROOT/"data"/"students.db"
DEPARTMENTS=("CSE","ECE","ME","CE","EEE")

def get_connection(read_only=True):
    if read_only:
        database_uri=DATABASE_PATH.resolve().as_uri()+"?mode=ro"
        connection=sqlite3.connect(database_uri,uri=True)
    else:
        connection=sqlite3.connect(DATABASE_PATH)
    connection.row_factory=sqlite3.Row
    return connection

def list_departments():
    return list(DEPARTMENTS)

def validate_filters(department=None,year=None):
    if department is not None:
        if not isinstance(department,str):
            raise ValueError("Department must be a string.")
        department=department.strip().upper()
        if department not in DEPARTMENTS:
            raise ValueError(f"Invalid department. Allowed values: {DEPARTMENTS}")
    if year is not None:
        if isinstance(year,bool) or not isinstance(year,int) or not 1<=year<=4:
            raise ValueError("Year must be an integer between 1 and 4.")
    return department,year

def _build_where(department=None,year=None):
    department,year=validate_filters(department,year)
    conditions=[]
    params=[]
    if department is not None:
        conditions.append("department = ?")
        params.append(department)
    if year is not None:
        conditions.append("year = ?")
        params.append(year)
    where_clause=" WHERE "+" AND ".join(conditions) if conditions else ""
    return where_clause,tuple(params)

def count_students(department=None,year=None):
    where,params=_build_where(department,year)
    query="SELECT COUNT(*) AS total FROM students"+where
    with closing(get_connection()) as connection:
        row=connection.execute(query,params).fetchone()
    return {"count":row["total"]}

def average_cgpa(department=None,year=None):
    where,params=_build_where(department,year)
    query="SELECT AVG(cgpa) AS average_cgpa FROM students"+where
    with closing(get_connection()) as connection:
        row=connection.execute(query,params).fetchone()
    result=row["average_cgpa"]
    return {"average_cgpa":round(result,2) if result is not None else None}

def department_stats():
    query="""
        SELECT department,COUNT(*) AS student_count,
        ROUND(AVG(cgpa),2) AS average_cgpa,
        MIN(cgpa) AS minimum_cgpa,MAX(cgpa) AS maximum_cgpa
        FROM students GROUP BY department ORDER BY department
    """
    with closing(get_connection()) as connection:
        rows=connection.execute(query).fetchall()
    return [dict(row) for row in rows]

def students_by_year(year):
    validate_filters(year=year)
    query="SELECT * FROM students WHERE year = ? ORDER BY student_id"
    with closing(get_connection()) as connection:
        rows=connection.execute(query,(year,)).fetchall()
    return [dict(row) for row in rows]

def get_student(student_id):
    if isinstance(student_id,bool) or not isinstance(student_id,int) or student_id<=0:
        raise ValueError("Student ID must be a positive integer.")
    query="SELECT * FROM students WHERE student_id = ?"
    with closing(get_connection()) as connection:
        row=connection.execute(query,(student_id,)).fetchone()
    return dict(row) if row is not None else None

def cgpa_histogram(bins=10,department=None,year=None):
    if isinstance(bins,bool) or not isinstance(bins,int) or not 1<=bins<=100:
        raise ValueError("Bins must be an integer between 1 and 100.")
    where,params=_build_where(department,year)
    query="SELECT cgpa FROM students"+where
    with closing(get_connection()) as connection:
        rows=connection.execute(query,params).fetchall()
    width=10.0/bins
    counts=[0]*bins
    for row in rows:
        index=min(int(row["cgpa"]/width),bins-1)
        counts[index]+=1
    histogram=[]
    for i,count in enumerate(counts):
        histogram.append({
            "lower_bound":round(i*width,2),
            "upper_bound":round((i+1)*width,2),
            "count":count
        })
    return {"total_students":len(rows),"bins":histogram}
