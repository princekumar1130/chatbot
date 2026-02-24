import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

question = input("Enter question: ").lower().strip()
answer = input("Enter answer: ")

cursor.execute("INSERT OR IGNORE INTO knowledge VALUES (?,?)", (question, answer))

conn.commit()
conn.close()

print("✅ Data added successfully!")