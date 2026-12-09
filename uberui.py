
import streamlit as st
import pandas as pd
import numpy as np
import pickle
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter
from math import radians, sin, cos, sqrt, atan2
from datetime import datetime, time

# Load trained model
with open("uber_model.pkl", "rb") as file:
    model = pickle.load(file)

# Page configuration
st.set_page_config(
    page_title="Uber Fare Prediction",
    page_icon="🚕",
    layout="centered"
)

st.title("Uber Fare Prediction")
st.write("Enter your ride details to estimate the fare.")

st.divider()

# Geocoder
geolocator = Nominatim(user_agent="nyc_uber_fare_prediction")
geocode = RateLimiter(
    geolocator.geocode,
    min_delay_seconds=1
)


@st.cache_data(ttl=86400)
def get_coordinates(address):
    location = geocode(
        address + ", New York, NY, USA",
        country_codes="us"
    )

    if location:
        return location.latitude, location.longitude

    return None


# Calculate distance using Haversine formula
def calculate_distance(lat1, lon1, lat2, lon2):

    lat1, lon1, lat2, lon2 = map(
        radians, [lat1, lon1, lat2, lon2]
    )

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1) * cos(lat1) * 0
        + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    )

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return 6371 * c


# Pickup location
st.header("Pickup Location")

pickup_address = st.text_input(
    "Pickup Address",
    placeholder="e.g. Times Square"
)

# Dropoff location
st.header("Dropoff Location")

dropoff_address = st.text_input(
    "Dropoff Address",
    placeholder="e.g. Central Park"
)

st.divider()

# Ride details
st.header("Ride Details")

passenger_count = st.selectbox(
    "Passenger Count",
    [1, 2, 3, 4, 5, 6]
)

col1, col2 = st.columns(2)

with col1:
    pickup_date = st.date_input(
        "Pickup Date",
        value=datetime.today().date()
    )

with col2:
    pickup_time = st.time_input(
        "Pickup Time",
        value=time(12, 0),
        step=60
    )

st.divider()

# Prediction
if st.button("Predict Fare", use_container_width=True):

    if not pickup_address or not dropoff_address:
        st.error("Please enter both pickup and dropoff addresses.")

    else:
        with st.spinner("Finding locations and predicting fare..."):

            pickup = get_coordinates(pickup_address)
            dropoff = get_coordinates(dropoff_address)

            if pickup is None or dropoff is None:
                st.error(
                    "Unable to find one or both locations. "
                    "Please enter valid New York addresses."
                )

            else:
                pickup_lat, pickup_long = pickup
                dropoff_lat, dropoff_long = dropoff

                distance_km = calculate_distance(
                    pickup_lat,
                    pickup_long,
                    dropoff_lat,
                    dropoff_long
                )

                # Extract date and time features
                pickup_datetime = datetime.combine(
                    pickup_date,
                    pickup_time
                )

                hour = pickup_datetime.hour
                day = pickup_datetime.day
                month = pickup_datetime.month
                year = pickup_datetime.year
                daysofweek = pickup_datetime.weekday()

                # Prepare input for model
                input_data = pd.DataFrame([{
                    "pickup_longitude": pickup_long,
                    "pickup_latitude": pickup_lat,
                    "dropoff_longitude": dropoff_long,
                    "dropoff_latitude": dropoff_lat,
                    "passenger_count": passenger_count,
                    "hour": hour,
                    "day": day,
                    "month": month,
                    "year": year,
                    "daysofweek": daysofweek,
                    "distance_km": distance_km
                }])

                # Predict fare
                prediction = model.predict(input_data)[0]

                # Convert time to 12-hour format with AM/PM
                formatted_time = pickup_datetime.strftime("%I:%M %p")

                # Display prediction
                st.success("Prediction completed!")

                st.subheader("Predicted Fare")
                st.title(f"${prediction:.2f}")

                st.write(f"**Pickup:** {pickup_address}")
                st.write(f"**Dropoff:** {dropoff_address}")
                st.write(
                    f"**Pickup Date:** "
                    f"{pickup_date.strftime('%d-%m-%Y')}"
                )
                st.write(f"**Pickup Time:** {formatted_time}")
                st.write(f"**Distance:** {distance_km:.2f} km")
                st.write(f"**Passengers:** {passenger_count}")
