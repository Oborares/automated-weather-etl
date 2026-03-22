import sqlite3


conn = sqlite3.connect('weather_data.db')
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS daily_weather")

create_table_query = """
CREATE TABLE daily_weather (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    city TEXT UNIQUE NOT NULL,
    temperature REAL,
    humidity INTEGER,
    weather_description TEXT,
    extraction_date TEXT
);
"""

cursor.execute(create_table_query)
conn.commit()
conn.close()
