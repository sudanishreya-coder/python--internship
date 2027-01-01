import json
from utils import fetch_json

# Weather API URL
url = "https://api.open-meteo.com/v1/forecast"

# Query parameters
params = {
    "latitude": 22.3039,
    "longitude": 70.8022,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
}

# Fetch weather data
data = fetch_json(url, params)

if data is not None:

    # Save response in JSON file
    with open("weather_response.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Weather data saved successfully!")

    # Get current weather
    weather = data["current"]

    # Print 3 selected fields
    print("\nCurrent Weather Details:")

    print("Temperature:", weather["temperature_2m"], "°C")

    print("Humidity:", weather["relative_humidity_2m"], "%")

    print("Wind Speed:", weather["wind_speed_10m"], "km/h")

else:
    print("Failed to fetch weather data.")