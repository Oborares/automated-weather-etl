import smtplib
from email.message import EmailMessage
import sqlite3
import logging

def send_weather_email(db_name="weather_data.db"):
    try:
        
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()
       
        cursor.execute("SELECT city, temperature, weather_description FROM daily_weather")
        records = cursor.fetchall() 
        conn.close()

        if not records:
            logging.warning("No data in database to email.")
            return

       
        body = "Good morning! Here is your daily weather report for Romania:\n\n"
        for row in records:
            city, temp, desc = row[0], row[1], row[2]
            body += f"🌤️ {city}: {temp}°C ({desc})\n"
        
        body += "\nStay awesome,\nYour Automated Python Bot 🤖"

        
        SENDER_EMAIL = "your email" 
        APP_PASSWORD = "your App password" 
        
        
        RECEIVER_EMAILS = "your friends emails" 

      
        msg = EmailMessage()
        msg.set_content(body)
        msg['Subject'] = "Daily Romanian Weather Report 🇷🇴"
        msg['From'] = SENDER_EMAIL
        
        
        msg['To'] = SENDER_EMAIL 
        msg['Bcc'] = RECEIVER_EMAILS

     
        logging.info("Connecting to email server...")
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.send_message(msg)
        server.quit()
        
        logging.info("Weather report emailed successfully!")

    except Exception as e:
        logging.error(f"Failed to send email: {e}")