import sqlite3

# Connect to (or create) the database file
conn = sqlite3.connect('corporate.db')
cursor = conn.cursor()

# 1. Create Tables
cursor.execute('''
CREATE TABLE IF NOT EXISTS departments (
    dept_id INTEGER PRIMARY KEY,
    dept_name TEXT NOT NULL
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY,
    emp_name TEXT NOT NULL,
    dept_id INTEGER,
    FOREIGN KEY (dept_id) REFERENCES departments (dept_id)
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS projects (
    project_id INTEGER PRIMARY KEY,
    project_name TEXT NOT NULL,
    managing_dept_id INTEGER,
    FOREIGN KEY (managing_dept_id) REFERENCES departments (dept_id)
)''')

# 2. Insert Sample Data
# Departments
depts = [(1, 'AI Research'), (2, 'Human Resources')]
cursor.executemany('INSERT OR IGNORE INTO departments VALUES (?,?)', depts)

# Employees
# Alice is in AI Research, Bob is in HR
emps = [(101, 'Alice', 1), (102, 'Bob', 2)]
cursor.executemany('INSERT OR IGNORE INTO employees VALUES (?,?,?)', emps)

# Projects
# Only AI Research manages a project ("Project Alpha")
projs = [(501, 'Project Alpha', 1)]
cursor.executemany('INSERT OR IGNORE INTO projects VALUES (?,?,?)', projs)

conn.commit()
conn.close()

print("Database 'corporate.db' created successfully with sample data.")