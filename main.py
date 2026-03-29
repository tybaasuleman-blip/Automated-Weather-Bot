import requests
import smtplib
from email.message import EmailMessage
import datetime

# --- CONFIGURATION ---
API_KEY = "5d5b29856ba39b6ffe7ed69a17475059"
CITY = "Lahore"
SENDER_EMAIL = "tybaasuleman@gmail.com"
APP_PASSWORD = "rkbyknksffhtzbbb"  # Your 16-character Google App Password
RECEIVER_EMAIL = "tybaasuleman@gmail.com"

def get_weather():
    # Fetching weather for Lahore in Metric (Celsius)
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            temp = data['main']['temp']
            desc = data['weather'][0]['description'].capitalize()
            humidity = data['main']['humidity']
            
            summary = (
                f"Good Morning, Tyba!\n\n"
                f"Here is your daily weather report for {CITY}:\n"
                f"------------------------------------------\n"
                f"🌡️ Temperature: {temp}°C\n"
                f"☁️ Condition: {desc}\n"
                f"💧 Humidity: {humidity}%\n"
                f"------------------------------------------\n"
                f"Have a productive day!"
            )
            return summary
        else:
            print(f"Weather API Error: {response.status_code}")
            return None
    except Exception as e:
        print(f"Connection Error: {e}")
        return None

def send_email(content):
    msg = EmailMessage()
    msg.set_content(content)
    
    date_today = datetime.date.today().strftime("%B %d, %Y")
    msg['Subject'] = f"Daily Weather Report - {date_today}"
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL

    try:
        # Connect to Gmail using SSL on port 465
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(SENDER_EMAIL, APP_PASSWORD)
            smtp.send_message(msg)
            print("✅ Success: Weather report sent to your inbox!")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")

if __name__ == "__main__":
    print("Fetching weather data...")
    report = get_weather()
    
    if report:
        print("Sending email...")
        send_email(report)
    else:
        print("Process stopped: Could not retrieve weather data.")