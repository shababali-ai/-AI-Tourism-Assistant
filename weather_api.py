import requests
from config import get_secret


def get_weather(city: str) -> dict:
    api_key = get_secret("OPENWEATHER_API_KEY")
    if not api_key:
        return {
            "ok": False,
            "message": "Weather API is not configured yet. Add OPENWEATHER_API_KEY to secrets.",
        }
    try:
        response = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"q": f"{city},PK", "appid": api_key, "units": "metric"},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
        return {
            "ok": True,
            "temperature": round(data["main"]["temp"], 1),
            "description": data["weather"][0]["description"].title(),
            "source": "OpenWeatherMap",
        }
    except Exception as exc:
        return {"ok": False, "message": f"Could not fetch weather: {exc}"}
