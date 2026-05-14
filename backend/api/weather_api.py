import sys
import os

# 🔥 ADD THIS FIRST
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import requests
from config.settings import OPENWEATHER_API_KEY


def get_weather(lat, lon):
    try:
        if OPENWEATHER_API_KEY and OPENWEATHER_API_KEY != "your_openweather_api_key_here":
            url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                res = response.json()
                if "main" in res:
                    return {
                        "temperature": res["main"]["temp"],
                        "humidity": res["main"]["humidity"],
                        "rainfall": res.get("rain", {}).get("1h", 0)
                    }

    except Exception as e:
        print("Weather API exception:", e)

    # Fallback: simulated weather based on season
    from datetime import datetime
    month = datetime.now().month
    if month in [3, 4, 5]:  # Summer
        return {"temperature": 34, "humidity": 40, "rainfall": 5}
    elif month in [6, 7, 8, 9]:  # Monsoon
        return {"temperature": 28, "humidity": 75, "rainfall": 50}
    else:  # Winter
        return {"temperature": 24, "humidity": 55, "rainfall": 10}