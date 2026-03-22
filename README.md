# ⛅ Automated Weather ETL Pipeline & Notifier

## Project Overview
A lightweight, fully automated Data Engineering pipeline that extracts daily weather data for multiple Romanian cities, transforms the data into a clean tabular format, loads it into a local SQLite database using an Upsert strategy, and emails a formatted report to end-users. 

## 🛠️ Technologies Used
* **Python 3:** Core programming language.
* **OpenWeatherMap API:** Source system for raw weather data.
* **SQLite:** Local relational database for data storage.
* **Windows Task Scheduler:** Orchestration and daily automation.
* **smtplib & logging:** Built-in Python libraries for email serving and pipeline monitoring.

## 🏗️ Pipeline Architecture
1. **Extract:** Connects to the OpenWeatherMap REST API to pull live JSON data for Cluj-Napoca, Oradea, Bucuresti, and Craiova.
2. **Transform:** Parses the nested JSON, converts temperatures from Kelvin to Celsius, and translates Unix timestamps into human-readable Event Times.
3. **Load:** Connects to a SQLite database and performs an **Upsert** (`ON CONFLICT DO UPDATE`) to ensure idempotency and prevent duplicate records.
4. **Notify:** Queries the clean database, formats the data into a daily report, and securely distributes it via email using BCC. 
5. **Monitor:** Implements a Rotating File Handler to log pipeline successes, failures, and execution times.

## 🚀 How to Run Locally
1. Clone the repository.
2. Create an OpenWeatherMap account and get a free API Key.
3. Update `main.py` and `notify.py` with your credentials.
4. Run `python setup_db.py` to initialize the database schema.
5. Run `python main.py` to execute the ETL pipeline and send the email.