import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS knowledge (
    question TEXT UNIQUE,
    answer TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully!")