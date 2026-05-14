import sys
import os

# 🔥 ADD THIS FIRST
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import requests
from config.settings import OPENWEATHER_API_KEY


def get_coordinates(city):
    try:
        # Fallback hardcoded coords for common Karnataka cities (no API key needed)
        CITY_COORDS = {
            "bengaluru": (12.97, 77.59),
            "bangalore": (12.97, 77.59),
            "mysuru": (12.30, 76.64),
            "mysore": (12.30, 76.64),
            "hubli": (15.36, 75.13),
            "hubballi": (15.36, 75.13),
            "dharwad": (15.46, 75.01),
            "belagavi": (15.85, 74.50),
            "belgaum": (15.85, 74.50),
            "davangere": (14.46, 75.92),
            "davanagere": (14.46, 75.92),
            "mangaluru": (12.91, 74.86),
            "mangalore": (12.91, 74.86),
            "shivamogga": (13.93, 75.57),
            "shimoga": (13.93, 75.57),
            "tumkur": (13.34, 77.10),
            "tumakuru": (13.34, 77.10),
            "ballari": (15.14, 76.92),
            "bellary": (15.14, 76.92),
            "vijayapura": (16.83, 75.71),
            "bijapur": (16.83, 75.71),
            "kalaburagi": (17.33, 76.84),
            "gulbarga": (17.33, 76.84),
            "udupi": (13.35, 74.75),
            "hassan": (13.01, 76.10),
            "chitradurga": (14.23, 76.40),
            "raichur": (16.20, 77.36),
            "bidar": (17.91, 77.52),
            "kolar": (13.14, 78.13),
            "chikkaballapur": (13.43, 77.73),
            "mandya": (12.52, 76.90),
            "bagalkot": (16.18, 75.70),
            "gadag": (15.42, 75.62),
            "haveri": (14.79, 75.40),
            "koppal": (15.35, 76.15),
            "karwar": (14.80, 74.13),
        }

        key = city.strip().lower()
        if key in CITY_COORDS:
            print(f"Geocode (local): {city} -> {CITY_COORDS[key]}")
            return CITY_COORDS[key]

        # Try OpenWeatherMap API
        if OPENWEATHER_API_KEY and OPENWEATHER_API_KEY != "your_openweather_api_key_here":
            url = f"http://api.openweathermap.org/geo/1.0/direct?q={city},IN&limit=5&appid={OPENWEATHER_API_KEY}"
            res = requests.get(url, timeout=10).json()

            if isinstance(res, list) and res:
                for place in res:
                    if place.get("country") == "IN" and city.lower() in place.get("name", "").lower():
                        return place["lat"], place["lon"]
                for place in res:
                    if place.get("country") == "IN":
                        return place["lat"], place["lon"]

        return {"error": "City not found in local database and geocoding API unavailable. Try a nearby major city."}

    except Exception as e:
        print("Geocode error:", e)
        return {"error": f"Geocoding service error: {str(e)}"}