import sqlite3

for database in ["network.db", "university.db"]:
    conn = sqlite3.connect(database)

    tables = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    ).fetchall()

    print(database, tables)

    conn.close()