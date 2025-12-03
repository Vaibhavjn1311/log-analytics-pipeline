# 📊 Web Log Analytics Pipeline  
An end-to-end **Data Engineering project** that parses raw web server logs, cleans and transforms them into structured data, loads them into a SQLite database, performs analytical computations, and visualizes insights with a **Streamlit dashboard**.

This project demonstrates practical skills in **ETL pipelines, Python scripting, data cleaning, regex-based parsing, time-series analytics, and dashboard development**.

---

## 🚀 Features

### 🔹 1. Log Extraction & Parsing
- Reads Apache/Nginx-style web server logs.
- Uses **Regex** to extract:
  - IP Address  
  - Timestamp  
  - HTTP Method  
  - URL  
  - Status Code  
  - User Agent  

### 🔹 2. Data Cleaning & Validation
- Converts timestamps into proper datetime format.
- Handles malformed entries gracefully.
- Ensures consistent schema before loading.
- Filters out invalid rows automatically.

### 🔹 3. Database Loading (SQLite)
- Loads structured logs into a lightweight **SQLite database**.
- Enables further analytics using SQL + Pandas.

### 🔹 4. Analytics Generation
Generates key metrics:
- Top IP addresses  
- Most visited URLs  
- HTTP status code distribution  
- Request frequency per minute (time-series)  

Results are saved into `analytics.json`.

### 🔹 5. Interactive Dashboard (Streamlit)
- Clean visualization of:
  - Raw logs  
  - Top URLs/IPs  
  - Status code chart  
  - Requests per minute (line chart)  
- Automatically updates based on processed logs.

---

## 📁 Project Structure

```plaintext
log_dashboard/
│
├── logs/
│   └── server.log            # Raw log file
│
├── parse_logs.py             # Log extraction + parsing + cleaning
├── load_to_db.py             # Loads cleaned data into SQLite
├── analytics.py              # Performs analytics and saves json report
├── dashboard.py              # Streamlit dashboard for visualization
│
├── database.db               # Auto-created SQLite database
└── README.md                 # Documentation


# 📥 Installation Instructions

Install dependencies:

```bash
pip install pandas streamlit
```

## ▶️ HOW TO RUN THIS PROJECT (FULL STEPS + CODE)

Follow these steps in order:

---

### **STEP 1 — Add Your Log File**

Place your web server log file inside: logs/server.log


---

### **STEP 2 — Run Log Parsing**

This script reads `logs/server.log`, extracts fields, cleans data, and prints the number of parsed rows.

```bash
python3 parse_logs.py
```

```bash
python3 load_to_db.py
```
```bash
python3 analytics.py
```

```bash
streamlit run dashboard.py
```