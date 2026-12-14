
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL
        CHECK (department IN ('CSE', 'ECE', 'ME', 'CE', 'EEE')),
    year INTEGER NOT NULL
        CHECK (year BETWEEN 1 AND 4),
    cgpa REAL NOT NULL
        CHECK (cgpa BETWEEN 0 AND 10),
    gender TEXT,
    attendance_pct REAL NOT NULL
        CHECK (attendance_pct BETWEEN 0 AND 100),
    backlogs INTEGER NOT NULL
        CHECK (backlogs >= 0)
);

CREATE INDEX IF NOT EXISTS idx_students_department
ON students(department);

CREATE INDEX IF NOT EXISTS idx_students_year
ON students(year);
