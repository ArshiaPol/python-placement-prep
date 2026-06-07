import streamlit as st
import requests

# --- LAYER 1: THE DESIGN ---
st.set_page_config(page_title="Weather Pro", page_icon="🌤️")
st.title("🌍 Global Weather Dashboard")
st.markdown("Enter a city below to get live weather data.")

# --- LAYER 2: USER INPUT ---
# This replaces the old terminal 'input()'
city = st.text_input("City Name", placeholder="e.g. Tokyo, Paris, Mumbai")

# Your API Key from OpenWeather (Paste it between the quotes)
API_KEY = "fcb0132c03e9e079e46d52da20750573"

# --- LAYER 3: THE BRAINS (THE FUNCTION) ---
def get_weather_data(city_name):
    # This is the "secret recipe" URL that talks to the server
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric" # This ensures we get Celsius, not Fahrenheit
    }
    
    response = requests.get(base_url, params=params)
    return response.json() # This turns the web data into a Python dictionary

# --- LAYER 4: THE ACTION ---
if st.button("Check Weather"):
    if city:
        with st.spinner('Fetching data...'): # Adds a "loading" animation
            data = get_weather_data(city)
            
            # If the server finds the city (Status code 200 means "OK")
            if data.get("cod") == 200:
                # Digging into the JSON dictionary
                temp = data["main"]["temp"]
                humidity = data["main"]["humidity"]
                description = data["weather"][0]["description"].title()
                icon_code = data["weather"][0]["icon"]
                
                # Show the data in beautiful columns
                st.subheader(f"Current Weather in {city.title()}")
                
                # Display a weather icon from the server
                icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
                st.image(icon_url)

                col1, col2 = st.columns(2)
                col1.metric("Temperature", f"{temp}°C")
                col2.metric("Humidity", f"{humidity}%")
                
                st.info(f"The condition is: **{description}**")
            else:
                # If user typed "Asgard" or made a typo
                st.error("⚠️ City not found. Please try again!")
    else:
        st.warning("Please enter a city name first!")
