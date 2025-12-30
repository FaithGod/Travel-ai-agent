import requests

def get_weather(latitude, longitude, days):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&daily=temperature_2m_max&timezone=auto"
    data = requests.get(url).json()["daily"]

    weather = []
    for i in range(days):
        weather.append({"date": data["time"][i], "temp": data["temperature_2m_max"][i]})
    return weather
