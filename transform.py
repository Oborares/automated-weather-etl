import datetime

def clean_weather_data(raw_data):
    if not raw_data:
        return None
        
    
    city = raw_data["name"]
    humidity = raw_data["main"]["humidity"]
    weather_description = raw_data["weather"][0]["description"]
    
    
    temp_kelvin = raw_data["main"]["temp"]
    temp_celsius = round(temp_kelvin - 273.15, 2)
    
    unix_timestamp = raw_data["dt"]
    date_obj = datetime.datetime.fromtimestamp(unix_timestamp)
    extraction_date = date_obj.strftime('%Y-%m-%d %H:%M:%S')
    
    return {
        "city": city,
        "temperature": temp_celsius,
        "humidity": humidity,
        "description": weather_description,
        "date": extraction_date
    }