import requests
from langchain.tools import tool
import os
from dotenv import load_dotenv  

load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")


@tool
def get_weather(location: str) -> str:
    """Get real-time weather information for a location."""
    
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": location,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"  # Celsius
    }

    response = requests.get(url, params=params)
    
    if response.status_code != 200:
        return f"Unable to fetch weather for {location}"

    data = response.json()

    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]

    return (
        f"Weather in {location}:\n"
        f"🌡 Temperature: {temp}°C\n"
        f"🤗 Feels like: {feels_like}°C\n"
        f"💧 Humidity: {humidity}%\n"
        f"☁ Condition: {description}"
    )
