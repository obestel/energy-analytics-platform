import os
from datetime import datetime

import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")
CITY = "Sydney,AU"
URL = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

def fetch_weather():
    response = requests.get(URL)
    data = response.json()

    print(data)
    
    df = pd.DataFrame([{
        "timestamp": datetime.utcfromtimestamp(data["dt"]),
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "cloud_cover": data["clouds"]["all"],
        "weather": data["weather"][0]["main"]
    }])
    
    return df


if __name__ == '__main__':
    print(fetch_weather())