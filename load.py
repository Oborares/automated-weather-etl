import sqlite3

def load_weather_data(data, db_name="weather_data.db"):
    if not data:
        print("No data to load.")
        return

    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        
        insert_query = """
        INSERT INTO daily_weather (city, temperature, humidity, weather_description, extraction_date)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(city) DO UPDATE SET 
            temperature=excluded.temperature,
            humidity=excluded.humidity,
            weather_description=excluded.weather_description,
            extraction_date=excluded.extraction_date;
        """

        values = (
            data['city'],
            data['temperature'],
            data['humidity'],
            data['description'],
            data['date']
        )

        cursor.execute(insert_query, values)
        conn.commit()
        
        print(f"Successfully upserted data for {data['city']}!")

    except sqlite3.Error as error:
        print(f"Failed to insert/update data in sqlite table: {error}")
        
    finally:
        if conn:
            conn.close()
        