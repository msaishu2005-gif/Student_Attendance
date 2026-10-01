import sqlite3
import pandas as pd

conn = sqlite3.connect("attendance.db")

query = """
SELECT student_id, name, date, time, status
FROM attendance
"""

data = pd.read_sql_query(query, conn)

print("\nATTENDANCE REPORT")
print("=================")

print(data)

data.to_csv(
    "attendance_report.csv",
    index=False
)

print("\nReport saved as attendance_report.csv")

conn.close()