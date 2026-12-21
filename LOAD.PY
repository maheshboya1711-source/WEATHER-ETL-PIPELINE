from sqlalchemy import create_engine


def load_weather(df):
    engine = create_engine("mysql+pymysql://root:YOUR_PASSWORD@localhost/weather_db")
    df.to_sql("daily_weather", engine, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows into daily_weather")