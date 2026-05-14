import sys
import os

# 🔥 ADD THIS FIRST
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import requests
from config.settings import OPENWEATHER_API_KEY

def get_forecast(lat, lon):
    try:
        if OPENWEATHER_API_KEY and OPENWEATHER_API_KEY != "your_openweather_api_key_here":
            url = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"
            response = requests.get(url, timeout=10)

            if response.status_code == 200:
                res = response.json()
                if "list" in res:
                    temps = []
                    rainfall = []
                    for item in res["list"][:10]:
                        temps.append(item["main"]["temp"])
                        rain = item.get("rain", {}).get("3h", 0)
                        rainfall.append(rain)
                    if temps:
                        return {
                            "avg_temp": sum(temps) / len(temps),
                            "total_rainfall": sum(rainfall)
                        }
    except Exception as e:
        print("Forecast API error:", e)

    # Fallback
    from datetime import datetime
    month = datetime.now().month
    if month in [3, 4, 5]:
        return {"avg_temp": 34, "total_rainfall": 5}
    elif month in [6, 7, 8, 9]:
        return {"avg_temp": 28, "total_rainfall": 50}
    else:
        return {"avg_temp": 24, "total_rainfall": 10}