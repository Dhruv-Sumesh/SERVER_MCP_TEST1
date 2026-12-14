# Student MCP Server

A database-backed Model Context Protocol (MCP) server built using Python, FastMCP and SQLite. The server exposes student database operations as MCP tools that can be tested through the MCP Inspector.

## 1. Project Structure

```text
student-mcp-server/
│
├── .venv/
│
├── data/
│   ├── students.db
│   └── schema.sql
│
├── scripts/
│   └── seed.py
│
├── src/
│   └── student_mcp/
│       ├── __init__.py
│       ├── db.py
│       └── server.py
│
├── tests/
│
├── pyproject.toml
└── README.md
```

## 2. Prerequisites

- Python 3.10 or later
- pip
- uv
- Node.js (required by the MCP Inspector tooling)

## 3. Initial Setup

Open the terminal and navigate to the project directory:

```bash
cd ~/Desktop/student-mcp-server
```

Create a virtual environment if one does not already exist:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install "mcp[cli]"
python -m pip install uv
```

Install the project in editable mode:

```bash
python -m pip install -e .
```

Editable installation makes the `student_mcp` package importable from the `src/` directory without manually configuring Python paths.

Verify the installations:

```bash
which python
which mcp
which uv
uv --version
```

## 4. Database Seeding

The project uses SQLite to store synthetic student records.

Before starting the MCP server, populate the database using the seed script.

Run:

```bash
PYTHONPATH=src python scripts/seed.py
```

This executes `seed.py`, which creates and populates the student database.

Verify that the database exists:

```bash
ls -lh data/students.db
```

Verify the number of records:

```bash
python -c "import sqlite3; c=sqlite3.connect('data/students.db'); print(c.execute('SELECT COUNT(*) FROM students').fetchone()); c.close()"
```

The output displays the total number of student records.

**Note:** Check the implementation of `seed.py` before rerunning it. Depending on its logic, rerunning the script may recreate the database or insert duplicate records.

## 5. Verify Python Imports

Before starting the server, verify that the database module can be imported:

```bash
python -c "from student_mcp import db; print('Database module imported successfully')"
```

Verify the MCP server import:

```bash
python -c "from student_mcp.server import mcp; print('MCP server imported successfully')"
```

If both commands execute successfully, the package installation and imports are working.

## 6. Running the MCP Server

Start the MCP development server using:

```bash
mcp dev src/student_mcp/server.py
```

This launches the MCP Inspector development environment.

The terminal displays the Inspector URL, typically:

```text
http://127.0.0.1:6274
```

Open the displayed URL in your browser.

Keep the terminal running while interacting with the Inspector.

## 7. Using MCP Inspector

MCP Inspector provides an interface to connect to and test the MCP server.

Follow these steps:

1. Open the MCP Inspector URL.
2. Configure the connection to your student MCP server if it is not already configured.
3. Connect to the server.
4. Navigate to the **Tools** section.
5. View the available tools registered in `server.py`.
6. Select a tool.
7. Provide the required input arguments.
8. Click **Run Tool**.
9. Inspect the returned output.

### Example Tool Tests

**count_students**

Tests the total number of student records or the supported filtered count, depending on the tool's input schema.

**cgpa_histogram**

Tests the CGPA distribution functionality.

If the tool accepts the following arguments, an example request is:

```json
{
    "limit": 10,
    "department": "CSE",
    "year": 3
}
```

The Inspector displays the result returned by the MCP server.

Always follow the actual input schema displayed by Inspector.

## 8. Complete Execution Workflow

Whenever you want to run the project again, follow this sequence.

### Step 1: Navigate to the project

```bash
cd ~/Desktop/student-mcp-server
```

### Step 2: Activate the virtual environment

```bash
source .venv/bin/activate
```

### Step 3: Seed the database

```bash
PYTHONPATH=src python scripts/seed.py
```

Only repeat this step when the database needs to be initialized or refreshed.

### Step 4: Start the MCP server

```bash
mcp dev src/student_mcp/server.py
```

### Step 5: Open MCP Inspector

Visit the URL displayed in the terminal.

### Step 6: Test the available tools

Navigate to Tools, select a tool, provide its arguments and execute it.

## 9. Troubleshooting

### A. uv: command not found

Install uv inside the active virtual environment:

```bash
python -m pip install uv
```

Verify:

```bash
which uv
uv --version
```

### B. ModuleNotFoundError: No module named 'student_mcp'

This happens when Python cannot locate the package inside the `src/` directory.

Install the project in editable mode:

```bash
python -m pip install -e .
```

Verify:

```bash
python -c "from student_mcp import db; print('Import successful')"
```

### C. MCP Inspector port already in use

If port 6274 is already occupied, identify the process:

```bash
lsof -i :6274
```

Stop the previous Inspector process using its PID:

```bash
kill <PID>
```

Then restart:

```bash
mcp dev src/student_mcp/server.py
```

Avoid launching multiple Inspector instances unnecessarily.

### D. Database not found

Verify that the database exists:

```bash
ls data/
```

If it has not been created, execute:

```bash
PYTHONPATH=src python scripts/seed.py
```

### E. Inspector reports spawn uv ENOENT

The Inspector cannot locate the uv executable.

Verify:

```bash
which uv
```

If unavailable, install it inside the active environment:

```bash
python -m pip install uv
```

Restart the Inspector after installation.

## 10. Architecture

The project follows a layered architecture:

**1. SQLite Database**

Stores synthetic student records.

**2. Database Module (db.py)**

Handles database connections, validation and parameterized SQL queries.

**3. MCP Server (server.py)**

Registers and exposes database operations as MCP tools.

**4. MCP Inspector**

Acts as the MCP client interface for connecting to the server, invoking tools and inspecting their responses.

```text
          MCP Inspector
                |
                | MCP Protocol
                |
          MCP Server
           server.py
                |
                |
         Database Module
              db.py
                |
                |
          SQLite Database
           students.db
```

## 11. Development Roadmap

- [x] Initialize Python project and virtual environment.
- [x] Configure SQLite database.
- [x] Implement database operations.
- [x] Set up MCP server.
- [x] Verify all MCP tools through Inspector.
- [x] Implement differential privacy mechanisms.
- [x] Integrate privacy-preserving statistical queries.
- [x] Test privacy guarantees and utility trade-offs.

---

**Project:** Student MCP Server

**Technology Stack:** Python, FastMCP, SQLite, MCP Inspector

**Next Milestone:** Integrating Differential Privacy into the MCP server.
