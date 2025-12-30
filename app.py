import streamlit as st
from agent import plan_trip

st.set_page_config(page_title="Travel Planner", page_icon="✈", layout="wide")

st.markdown("<h1 style='text-align:center; font-size:40px;'>✈ AI Travel Planner</h1>", unsafe_allow_html=True)
st.write("### Plan your trip with weather, hotel, places & itinerary — instantly.")

# ----------- Inputs ----------- #
source = st.text_input("Source City", placeholder="Enter starting point e.g. Pune")
destination = st.text_input("Destination City", placeholder="Enter destination e.g. Goa")
days = st.number_input("Trip Duration (Days)", 1, 15, 3)

# Temporary until auto-lat/long feature is added
latitude = st.number_input("Latitude", value=15.2993)
longitude = st.number_input("Longitude", value=74.1240)

st.markdown("---")

# ----------- Button ----------- #
if st.button("Generate Trip Plan", use_container_width=True):
    with st.spinner("✨ Creating your travel plan..."):
        try:
            result = plan_trip(source, destination, days, latitude, longitude)

            st.success("🎉 Trip Planned Successfully!")

            # ---- Brochure Style Breakdown using icons ---- #
            st.markdown(f"""
            <div style='font-size:22px; font-weight:700;'>🌍 Trip: {source} → {destination} ({days} Days)</div>
            <hr>
            """, unsafe_allow_html=True)

            # Splitting the generated text
            def part(key):
                if key in result:
                    try: return result.split(key)[1].split("•")[0]
                    except: return result.split(key)[1]
                return ""

            # Display sections
            sections = {
                "✈ Flight": "✈ Flight Details",
                "🏨 Hotel": "🏨 Hotel Recommendation",
                "📍 Places": "📍 Places to Visit",
                "🌦": "🌦 Weather Forecast",
                "💰": "💰 Estimated Budget",
                "🗓": "🗓 Suggested Itinerary"
            }

            for key, title in sections.items():
                if key in result:
                    st.markdown(f"<h3>{title}</h3>", unsafe_allow_html=True)
                    content = result.split(key)[1]
                    content = content.replace("📍", "").replace("✈", "").replace("🏨", "")
                    st.markdown(f"<div style='font-size:18px;'>{content}</div><br>", unsafe_allow_html=True)

        except Exception as e:
            st.error(f"Error: {e}")
