# 📊 Graph-Based Data Assistant

## 🚀 Overview

This project builds a graph-based data system from sales data and enables querying using natural language.

---

## 🏗️ Architecture

* Data → JSONL files
* Graph → NetworkX
* Query → Rule-based system
* UI → Streamlit

---

## 🔗 Graph Model

Customer → Order → Product

---

## ⚙️ Features

* Graph construction from raw data
* Top product identification
* Top customer identification
* Natural language query interface
* Guardrails for irrelevant queries

---

## 📁 Project Structure

```
graph-llm-system/
│
├── src/
│   ├── app.py
│   ├── explore.py
│
├── sessions/
│   ├── sample_queries.txt
│
├── README.md
├── requirements.txt
```

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
streamlit run src/app.py
```

---

## 🧪 Sample Queries

* Which product sells the most?
* Who is the top customer?
* Most popular item
* Who buys the most?

---

## 🧠 Approach

* Built graph relationships using NetworkX
* Computed insights using graph traversal
* Used rule-based query classification for reliability

---

## ⚠️ Guardrails

System only answers dataset-related queries.

---

## 👩‍💻 Author

Harshada Patil
