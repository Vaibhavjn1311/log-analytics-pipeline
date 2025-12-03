import sqlite3
from parse_logs import parse_logs

def load_to_db():
    df = parse_logs()

    conn = sqlite3.connect("database.db")
    df.to_sql("logs", conn, if_exists="replace", index=False)

    conn.close()
    print("Data loaded into database.db table 'logs'")

if __name__ == "__main__":
    load_to_db()
