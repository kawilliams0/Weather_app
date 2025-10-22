import streamlit as st
import requests
from myenv import API_KEY

st.title("🌦️ Mini Weather App")

city = st.text_input("City", "Bengaluru")

if st.button("Check Weather"):
    url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}&aqi=no"
    data = requests.get(url).json()

    if "error" in data:
        st.error("City not found. Try again!")
    else:
        c = data["current"]
        emoji = "☀️" if "sun" in c["condition"]["text"].lower() else "🌧️" if "rain" in c["condition"]["text"].lower() else "☁️"
        st.write(f"{emoji} **{data['location']['name']}, {data['location']['country']}** — {c['condition']['text']}")
        st.metric("Temperature", f"{c['temp_c']}°C")
        st.write(f"Humidity: {c['humidity']}% | Wind: {c['wind_kph']} km/h")
else:
    st.info("Enter a city and press the button 🔘")
