import sqlite3

# Connect to the database
conn = sqlite3.connect("database.db")
c = conn.cursor()

# Fetch all records
c.execute("SELECT * FROM users")
rows = c.fetchall()

# Print results
if rows:
    print("\n✅ Saved Users in Database:\n")
    for row in rows:
        print(row)
else:
    print("⚠️ No records found yet.")

conn.close()
