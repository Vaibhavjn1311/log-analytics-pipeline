import streamlit as st
import sqlite3
import pandas as pd

st.title("Web Log Analytics Dashboard")

conn = sqlite3.connect("database.db")

try:
    df = pd.read_sql_query("SELECT * FROM logs", conn)
except:
    st.error("ERROR: logs table not found. Run: python3 load_to_db.py")
    st.stop()

# Convert string time to datetime
df["time"] = pd.to_datetime(df["time"])

st.subheader("Raw Logs")
st.write(df)

st.subheader("Top IPs")
st.bar_chart(df["ip"].value_counts())

st.subheader("Top URLs")
st.bar_chart(df["url"].value_counts())

st.subheader("Status Distribution")
st.bar_chart(df["status"].value_counts())

st.subheader("Requests Per Minute")
st.line_chart(df.groupby(df["time"].dt.minute).size())
