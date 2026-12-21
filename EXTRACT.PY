import requests
import pandas as pd


def extract_weather():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 17.385,
        "longitude": 78.4867,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,windspeed_10m_max",
        "timezone": "Asia/Kolkata",
        "past_days": 30,
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()["daily"]
    return pd.DataFrame(data)