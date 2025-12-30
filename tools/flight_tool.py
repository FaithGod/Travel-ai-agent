import json

def search_flights(source, destination):
    with open("data/flights.json") as f:
        flights = json.load(f)

    for f in flights:
        if f["from"].lower() == source.lower() and f["to"].lower() == destination.lower():
            return f
    return {"message": "No direct flights found"}
