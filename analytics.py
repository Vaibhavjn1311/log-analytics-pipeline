import sqlite3
import pandas as pd
import json

def analytics():
    conn = sqlite3.connect("database.db")
    df = pd.read_sql_query("SELECT * FROM logs", conn)

    # Convert time string back to datetime
    df["time"] = pd.to_datetime(df["time"])

    results = {
        "top_ips": df["ip"].value_counts().head(5).to_dict(),
        "top_urls": df["url"].value_counts().head(5).to_dict(),
        "status_counts": df["status"].value_counts().to_dict(),
        "requests_per_minute": df.groupby(df['time'].dt.minute).size().to_dict()
    }

    with open("analytics.json", "w") as f:
        json.dump(results, f, indent=4)

    print("Analytics written to analytics.json")

if __name__ == "__main__":
    analytics()
