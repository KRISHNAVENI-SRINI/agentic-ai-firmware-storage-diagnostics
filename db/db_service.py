import sqlite3


def create_database():

    conn = sqlite3.connect("db/diagnostics.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS diagnostics (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        root_cause TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_root_cause(root_cause):

    conn = sqlite3.connect("db/diagnostics.db")

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO diagnostics (root_cause) VALUES (?)",
        (root_cause,)
    )

    conn.commit()
    conn.close()

def get_all_diagnostics():

    conn = sqlite3.connect("db/diagnostics.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM diagnostics")

    rows = cursor.fetchall()

    conn.close()

    return rows