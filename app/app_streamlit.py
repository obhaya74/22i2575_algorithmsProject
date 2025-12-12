import streamlit as st
import pandas as pd
import json
import os
import sys

# Add src directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
from dijkstra import dijkstra

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="Pakistan Shortest Path Finder",
    page_icon="🛣️",
    layout="wide"
)

# -------------------------------------------------
# CUSTOM CSS: Background, Cards, Button Hover, Footer
# -------------------------------------------------
st.markdown("""
<style>
/* Custom background */
.main {
    background-color: #F4F6F7 !important;
}

/* Button hover effect */
div.stButton > button:hover {
    background-color: #1ABC9C;
    color: white;
    border: none;
}

/* Title Styling */
.title {
    text-align: center;
    color: #2C3E50;
    font-size: 44px;
    font-weight: bold;
}

/* Info Card Styling */
.info-card {
    padding: 18px;
    background-color: #E8F6F3;
    border-radius: 10px;
    border-left: 6px solid #1ABC9C;
    font-size: 18px;
}

/* Footer styling */
.footer {
    text-align:center;
    margin-top: 40px;
    color: #7F8C8D;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------
st.sidebar.title("📌 Navigation")
st.sidebar.markdown("""
- Select Source & Destination  
- Calculate Path  
- View Travel Distance  
- Enable Map Visualization  
""")

st.sidebar.markdown("---")
st.sidebar.info("Built using Python, Streamlit & Dijkstra’s Algorithm")
st.sidebar.markdown("---")

# -------------------------------------------------
# LOAD DATA
# -------------------------------------------------
DATA_DIR = os.path.join('..', 'data')
CITIES_FILE = os.path.join(DATA_DIR, 'pak_cities.csv')
ADJ_FILE = os.path.join(DATA_DIR, 'adjacency.json')

@st.cache_data
def load_data():
    df = pd.read_csv(CITIES_FILE)
    with open(ADJ_FILE, 'r') as f:
        adj = json.load(f)
    cities = sorted(df["city"].tolist())
    return df, adj, cities

df, adj, cities = load_data()

# -------------------------------------------------
# TITLE SECTION
# -------------------------------------------------
st.markdown("<h1 class='title'>🇵🇰 Pakistan Shortest Path Finder</h1>", unsafe_allow_html=True)

st.markdown("""
<div class='info-card'>
Find the shortest and most efficient route between two Pakistani cities using real geographical distances 
and Dijkstra’s Algorithm.  
Visualize your journey on a light or dark-mode map and get estimated travel time!
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# -------------------------------------------------
# DROPDOWNS FOR CITY SELECTION
# -------------------------------------------------
st.subheader("🔍 Select Your Route")

col1, col2 = st.columns(2)
with col1:
    source = st.selectbox("🏙️ Source City:", cities)
with col2:
    target = st.selectbox("🌇 Destination City:", cities)

# -------------------------------------------------
# SESSION STATE INIT
# -------------------------------------------------
if "path" not in st.session_state:
    st.session_state.path = None
if "total_dist" not in st.session_state:
    st.session_state.total_dist = None

# -------------------------------------------------
# CALCULATE BUTTON
# -------------------------------------------------
if st.button("🚀 Calculate Shortest Path", use_container_width=True):
    if source == target:
        st.warning("⚠️ Source and destination cannot be the same!")
    else:
        path, total_dist = dijkstra(adj, source, target)

        if total_dist == float('inf'):
            st.error("❌ No route found between selected cities.")
        else:
            st.session_state.path = path
            st.session_state.total_dist = total_dist
            st.balloons()

st.markdown("---")

# -------------------------------------------------
# DISPLAY RESULTS
# -------------------------------------------------
if st.session_state.path is not None:
    # PATH DISPLAY
    st.markdown("### 🛣 Shortest Path")
    st.markdown(
        f"""
        <div style='background:#EBF5FB; padding:15px; border-radius:10px;
        text-align:center; font-size:20px; color:#1A5276;'>
        {' → '.join(st.session_state.path)}
        </div>
        """,
        unsafe_allow_html=True
    )

    # DISTANCE DISPLAY
    st.markdown("### 📏 Total Distance")
    st.markdown(
        f"""
        <div style='background:#FEF5E7; padding:15px; border-radius:10px;
        text-align:center; font-size:22px; color:#B9770E;'>
        {st.session_state.total_dist:.2f} km
        </div>
        """,
        unsafe_allow_html=True
    )

    # -------------------------------------------------
    # TRAVEL TIME CALCULATION
    # -------------------------------------------------
    AVERAGE_SPEED = 80  # km/h
    travel_hours = st.session_state.total_dist / AVERAGE_SPEED
    travel_minutes = travel_hours * 60

    st.markdown("### ⏱ Estimated Travel Time")
    st.markdown(
        f"""
        <div style='background:#E8F8F5; padding:15px; border-radius:10px;
        text-align:center; font-size:20px; color:#117A65;'>
        {travel_hours:.2f} hours (~{travel_minutes:.0f} minutes)
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    # -------------------------------------------------
    # MAP OPTIONS
    # -------------------------------------------------
    show_map = st.checkbox("🗺️ Show Route on Map")
    dark_mode = st.checkbox("🌙 Enable Dark Mode Map")

    if show_map:
        import folium
        from streamlit_folium import st_folium

        # Choose dark or light tiles
        tiles = "CartoDB DarkMatter" if dark_mode else "OpenStreetMap"

        # Coordinates dictionary
        coords = {
            row["city"]: [row["latitude"], row["longitude"]]
            for _, row in df.iterrows()
        }

        route_points = [coords[city] for city in st.session_state.path]

        # Center map on midpoint
        avg_lat = sum(p[0] for p in route_points) / len(route_points)
        avg_lon = sum(p[1] for p in route_points) / len(route_points)

        m = folium.Map(location=[avg_lat, avg_lon], zoom_start=6, tiles=tiles)

        # Draw route line
        folium.PolyLine(
            route_points,
            color="yellow" if dark_mode else "blue",
            weight=6,
            opacity=0.9
        ).add_to(m)

        # Add city markers
        for city in st.session_state.path:
            folium.Marker(coords[city], popup=city).add_to(m)

        st_folium(m, width=900, height=550)

# -------------------------------------------------
# FOOTER
# -------------------------------------------------
st.markdown(
    "<p class='footer'>Developed using Python, Streamlit & Dijkstra’s Algorithm © 2025</p>",
    unsafe_allow_html=True
)
