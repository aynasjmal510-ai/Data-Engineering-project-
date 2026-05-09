import requests
import json
import os
from datetime import datetime

CITIES = [
    {"name": "New York", "lat": 40.7128, "lon": -74.0060},
    {"name": "London", "lat": 51.5074, "lon": -0.1278},
    {"name": "Tokyo", "lat": 35.6895, "lon": 139.6917},
    {"name": "Paris", "lat": 48.8566, "lon": 2.3522},
    {"name": "Sydney", "lat": -33.8688, "lon": 151.2093},
    {"name": "Dubai", "lat": 25.2048, "lon": 55.2708},
    {"name": "Mumbai", "lat": 19.0760, "lon": 72.8777}
]

RAW_DATA_DIR = "data/raw"

def fetch_weather(city):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={city['lat']}&longitude={city['lon']}&current_weather=true&hourly=temperature_2m,relativehumidity_2m,windspeed_10m"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        data['city'] = city['name']
        data['ingestion_timestamp'] = datetime.now().isoformat()
        return data
    else:
        print(f"Failed to fetch data for {city['name']}")
        return None

def save_raw_data(data):
    if not os.path.exists(RAW_DATA_DIR):
        os.makedirs(RAW_DATA_DIR)
    
    filename = f"{data['city'].replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    filepath = os.path.join(RAW_DATA_DIR, filename)
    
    with open(filepath, 'w') as f:
        json.dump(data, f)
    print(f"Saved raw data to {filepath}")

def main():
    print("Starting weather data ingestion...")
    for city in CITIES:
        data = fetch_weather(city)
        if data:
            save_raw_data(data)
    print("Ingestion complete.")

if __name__ == "__main__":
    main()
