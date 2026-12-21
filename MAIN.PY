from extract import extract_weather
from transform import transform_weather
from load import load_weather

if _name_ == "_main_":
    raw = extract_weather()
    print("Extracted", len(raw), "rows")
    clean = transform_weather(raw)
    load_weather(clean)
    print("Pipeline finished")