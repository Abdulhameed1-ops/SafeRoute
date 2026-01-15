import streamlit as st
import pandas as pd
import pydeck as pdk

# Title
st.title("SafeRoute - School Safety Tracker")

# Input home & school
home = st.text_input("Enter your Home Location", "123 Main St, Abuja")
school = st.text_input("Enter your School Location", "ABC High School, Abuja")

# Predefined safe routes (mock coordinates)
routes = {
    "Route A": [(9.05785, 7.49508), (9.05850, 7.49600), (9.06000, 7.49800)],
    "Route B": [(9.05785, 7.49508), (9.05790, 7.49750), (9.06010, 7.49850)]
}

# Select route
route_name = st.selectbox("Select a Safe Route", list(routes.keys()))
selected_route = routes[route_name]

# Show map with route
df = pd.DataFrame(selected_route, columns=['lat', 'lon'])
st.pydeck_chart(pdk.Deck(
    map_style='mapbox://styles/mapbox/streets-v12',
    initial_view_state=pdk.ViewState(
        latitude=df['lat'].mean(),
        longitude=df['lon'].mean(),
        zoom=15,
        pitch=50,
    ),
    layers=[
        pdk.Layer(
            'LineLayer',
            data=df,
            get_source_position='[lon, lat]',
            get_target_position='[lon, lat]',
            get_color='[0, 128, 255]',
            get_width=5
        ),
        pdk.Layer(
            'ScatterplotLayer',
            data=df,
            get_position='[lon, lat]',
            get_color='[255, 0, 0]',
            get_radius=10
        )
    ]
))

# Mock alerts
st.markdown("### Alerts 🚨")
st.info("⚠️ Construction near Route A at 9.05850, 7.49600")
st.warning("⚠️ Traffic congestion at Route B at 9.05790, 7.49750")

# Parent dashboard demo
st.markdown("### Parent Dashboard")
st.write(f"Student {home} -> {school} is on {route_name}")
st.write("Estimated travel: 15 min (demo)")