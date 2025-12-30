import json

def recommend_hotels(city):
    with open("data/hotels.json") as f:
        hotels = json.load(f)

    city_hotels = [h for h in hotels if h["city"].lower() == city.lower()]

    return city_hotels[0] if city_hotels else {"message": "No hotels found"}
