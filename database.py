import sqlite3

# Connect to database
conn = sqlite3.connect("crm.db", check_same_thread=False)
cursor = conn.cursor()

# Create Leads Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS leads(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    company TEXT,
    email TEXT,
    phone TEXT,
    status TEXT
)
""")

conn.commit()


def add_lead(name, company, email, phone, status):
    cursor.execute("""
    INSERT INTO leads(name, company, email, phone, status)
    VALUES(?,?,?,?,?)
    """, (name, company, email, phone, status))

    conn.commit()


def get_leads():
    cursor.execute("SELECT * FROM leads")
    return cursor.fetchall()

def dashboard_stats():

    cursor.execute("SELECT COUNT(*) FROM leads")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM leads WHERE status='Won'")
    won = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM leads WHERE status='Lost'")
    lost = cursor.fetchone()[0]

    return total, won, lost