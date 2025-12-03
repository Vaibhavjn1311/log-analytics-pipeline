import re
import pandas as pd
import os

def parse_logs():
    os.makedirs("logs", exist_ok=True)

    pattern = r'(?P<ip>\d+\.\d+\.\d+\.\d+).*?\[(?P<time>[^\]]+)]\s"(?P<method>\w+)\s(?P<url>\S+)\s(?P<status>\d+)"\s"(?P<agent>[^"]+)"'

    records = []

    with open("logs/server.log", "r") as f:
        for line in f:
            match = re.match(pattern, line)
            if match:
                records.append(match.groupdict())

    df = pd.DataFrame(records)

    # Cleaning
    df["status"] = df["status"].astype(int)
    df["time"] = pd.to_datetime(df["time"], format="%d/%b/%Y:%H:%M:%S")

    print("Parsed rows:", len(df))
    return df

if __name__ == "__main__":
    parse_logs()
