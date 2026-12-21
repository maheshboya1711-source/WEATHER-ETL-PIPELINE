import pandas as pd


def transform_weather(df):
    df = df.rename(columns={
        "time": "date",
        "temperature_2m_max": "temp_max_c",
        "temperature_2m_min": "temp_min_c",
        "precipitation_sum": "rainfall_mm",
        "windspeed_10m_max": "wind_max_kmh",
    })
    df["date"] = pd.to_datetime(df["date"])
    df = df.drop_duplicates(subset="date")
    df = df.fillna({"rainfall_mm": 0})
    df = df.dropna(subset=["temp_max_c", "temp_min_c"])
    df["temp_avg_c"] = (df["temp_max_c"] + df["temp_min_c"]) / 2
    df["city"] = "Hyderabad"
    return df