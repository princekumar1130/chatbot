import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM knowledge")

rows = cursor.fetchall()

if rows:
    print("\nStored Questions & Answers:\n")
    for row in rows:
        print("Q:", row[0])
        print("A:", row[1])
        print("------------")
else:
    print("Database is empty")

conn.close()