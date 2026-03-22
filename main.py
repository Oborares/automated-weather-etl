import logging
from logging.handlers import RotatingFileHandler
from extract import get_weather_data
from transform import clean_weather_data
from load import load_weather_data
from notify import send_weather_email  
import time

log_handler = RotatingFileHandler('pipeline.log', maxBytes=1000000, backupCount=3)
logging.basicConfig(
    handlers=[log_handler],
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

API_KEY = "140a97557c34fe1b3b92b391dee5fb4e"
CITIES = ["Cluj-Napoca", "Oradea", "Bucharest", "Craiova"] 

logging.info("Starting ETL Pipeline...")

for city in CITIES:
    logging.info(f"Extracting data for {city}...")
    raw_json = get_weather_data(city, API_KEY)
    
    if raw_json: 
        clean_data = clean_weather_data(raw_json)
        
        if clean_data: 
            load_weather_data(clean_data)
            logging.info(f"Successfully loaded data for {city}.")
        else:
            logging.error(f"Transformation failed for {city}.")
    else:
        logging.error(f"Extraction failed for {city}.")
    
    time.sleep(1) 

# --- NEW: Send the Email Report ---
logging.info("Preparing to send email report...")
send_weather_email()

logging.info("Pipeline Complete.")
logging.info("-" * 40)