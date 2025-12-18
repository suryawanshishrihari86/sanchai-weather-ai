import os
import requests
from dotenv import load_dotenv

load_dotenv()

def get_weather(city: str) -> str:
    api_key = os.getenv("WEATHER_API_KEY")

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={api_key}&units=metric"
    )

    response = requests.get(url)
    data = response.json()

    if response.status_code != 200:
        return "Could not fetch weather data."

    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]

    return f"It is {temp}°C with {desc} in {city}."
