from tools.flight_tool import search_flights
from tools.hotel_tool import recommend_hotels
from tools.places_tool import recommend_places
from tools.weather_tool import get_weather
from tools.budget_tool import estimate_budget

def plan_trip(source, destination, days, lat, lon):

    flight = search_flights(source, destination)
    hotel = recommend_hotels(destination)
    places = recommend_places(destination)
    weather = get_weather(lat, lon, days)

    flight_price = flight.get("price", 6000) if isinstance(flight, dict) else 6000
    hotel_price = hotel.get("price_per_night", 3000) if isinstance(hotel, dict) else 3000
    budget = estimate_budget(flight_price, hotel_price, days)

    trip = f"🌍 Trip: {source} → {destination} ({days} Days)\n\n"
    trip += f"✈ Flight → {flight}\n"
    trip += f"🏨 Hotel → {hotel}\n\n"

    trip += "📍 Places to Visit:\n"
    for p in places["places"]:
        trip += f"• {p['name']} ({p['type']}, ⭐ {p['rating']})\n"

    trip += "\n🌦 Weather Forecast:\n"
    for w in weather:
        trip += f"• {w['date']} → {w['temp']}°C\n"

    trip += f"\n💰 Estimated Budget: ₹{budget}\n"

    trip += "\n🗓 Suggested Itinerary:\n"
    for i in range(1, days+1):
        trip += f"• Day {i}: Explore top attractions + food + market\n"

    return trip
