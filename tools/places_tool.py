import json

def recommend_places(city):
    with open("data/places.json") as f:
        places = json.load(f)

    results = []
    # places.json is a list (I saw your file)
    for p in places:
        if p.get("city", "").lower() == city.lower():
            results.append(p)

    return {"places": results}
