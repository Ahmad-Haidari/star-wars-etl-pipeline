# 🛠️ Star Wars Census — Python ETL Project

A local Python ETL pipeline that ingests data from the **Star Wars API (SWAPI)**, normalizes nested relationships, and persists the data into a **PostgreSQL** database for analytics.

This project simulates a real-world **data engineering workflow**, including API pagination, data normalization, environment management, and SQL-based analytics.

---

## 🚀 Features

* Fetches **all paginated data** from SWAPI People endpoint
* Resolves relational data using **homeworld URLs**
* Caches planet requests to avoid redundant API calls
* Cleans and normalizes semi-structured JSON data
* Loads data into a local **PostgreSQL** database
* Runs analytical queries using SQL & Pandas
* Secure credential handling with `.env` files

---

## 🧱 Project Structure

```
star_wars_challenge/
├── .gitignore
├── requirements.txt
├── etl.py
├── analytics.py
└── README.md
```

---

## 🔧 Technologies Used

* Python 3
* Requests
* Pandas
* SQLAlchemy
* PostgreSQL
* python-dotenv

---

## 🧠 Data Sources

* People: [https://swapi.dev/api/people/](https://swapi.dev/api/people/)
* Planets: [https://swapi.dev/api/planets/](https://swapi.dev/api/planets/)

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone <your-repo-url>
cd star_wars_challenge
```

### 2️⃣ Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Create `.env` file

```ini
POSTGRES_USER=your_user
POSTGRES_PASSWORD=your_password
POSTGRES_DB=starwars
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

### 5️⃣ Create database

```sql
CREATE DATABASE starwars;
```

---

## ▶️ Run the ETL Pipeline

```bash
python etl.py
```

This will create and populate the `characters` table.

---

## 📊 Run Analytics

```bash
python analytics.py
```

Example analytics include:

* Tallest characters
* Average height by homeworld climate
* Character count per planet

---

## ✅ Example Result

* Total characters loaded: **82**
* Data successfully normalized and analyzed

---

## 🧪 Sample SQL Query

```sql
SELECT homeworld_climate, AVG(height)
FROM characters
GROUP BY homeworld_climate;
```

---

## 🎯 Learning Outcomes

* API pagination handling
* ETL pipeline design
* Data normalization
* SQL analytics
* Secure environment configuration

---

## 📌 Notes

* `.env` file is excluded from version control
* ETL process is idempotent and can be safely re-run

---

## ✨ Author

**Ahmad Haidari**
Aspiring Data Engineer 🚀
