from pathlib import Path
import folium
import joblib
import numpy as np
import pandas as pd
import streamlit as st
from streamlit_folium import st_folium

st.set_page_config(
    page_title="California Home Valuation Engine",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
[data-testid="stStatusWidget"] {
    visibility: hidden;
    height: 0px;
}

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.hero-banner {
    background: linear-gradient(135deg, #064E3B 0%, #0F4C5C 100%);
    padding: 2.25rem 2rem;
    border-radius: 18px;
    color: #FFFFFF;
    text-align: center;
    margin-bottom: 1.5rem;
    border-bottom: 4px solid #D97706;
}
.hero-banner h1 {
    font-size: 2.35rem !important;
    font-weight: 800 !important;
    margin: 0 0 0.4rem 0 !important;
    color: #FFFFFF !important;
}
.hero-banner p {
    font-size: 1.05rem;
    margin: 0;
    color: #E6F4EA;
}

.premium-card {
    background-color: #FFFFFF;
    border-radius: 16px;
    padding: 1.75rem;
    border: 1px solid #E2E8F0;
    border-top: 5px solid #064E3B;
    box-shadow: 0 8px 20px rgba(15, 23, 42, 0.05);
}

.valuation-label {
    text-transform: uppercase;
    font-size: 0.8rem;
    font-weight: 700;
    color: #64748B;
    letter-spacing: 1.5px;
    margin-bottom: 0.35rem;
}

.valuation-price {
    font-size: 3.1rem;
    font-weight: 800;
    color: #064E3B;
    line-height: 1.1;
    font-variant-numeric: tabular-nums;
}

.range-badge {
    display: inline-block;
    background-color: #E6F4EA;
    color: #064E3B;
    padding: 0.35rem 0.75rem;
    border-radius: 999px;
    font-size: 0.85rem;
    font-weight: 600;
    margin-top: 0.75rem;
    border: 1px solid #A7F3D0;
}

.kpi-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.85rem;
    margin-top: 1.25rem;
}

.kpi-box {
    background-color: #F8FAFC;
    border-radius: 12px;
    padding: 0.95rem;
    border: 1px solid #E2E8F0;
    text-align: center;
}

.kpi-box-val {
    font-size: 1.25rem;
    font-weight: 700;
    color: #0F172A;
    font-variant-numeric: tabular-nums;
}

.kpi-box-lbl {
    font-size: 0.72rem;
    color: #64748B;
    text-transform: uppercase;
    font-weight: 600;
    letter-spacing: 0.8px;
    margin-top: 0.2rem;
}

.footer-text {
    text-align: center;
    font-size: 0.85rem;
    color: #64748B;
    margin-top: 2.5rem;
    padding-top: 1rem;
    border-top: 1px solid #E2E8F0;
}

.footer-text a {
    color: #064E3B;
    text-decoration: none;
    font-weight: 600;
}
</style>
""".strip(),
    unsafe_allow_html=True,
)

BASE_DIR = Path(__file__).resolve().parent


@st.cache_resource
def load_model():
    for fname in ("california_housing_rf_compressed.joblib", "california_housing_rf.joblib"):
        path = BASE_DIR / fname
        if path.exists():
            try:
                return joblib.load(path), None
            except Exception as exc:
                return None, f"Found {fname} in {BASE_DIR}, but failed to load it: {exc}"
    return None, f"Model file not found in {BASE_DIR}."


st.markdown(
    """
<div class="hero-banner">
<h1>🏠 California Home Valuation Engine</h1>
<p>Instant Residential Value Estimates &amp; Interactive Location Context</p>
</div>
""".strip(),
    unsafe_allow_html=True,
)

CITY_PRESETS = {
    "Custom Coordinates": (34.0522, -118.2437),
    "Los Angeles": (34.0522, -118.2437),
    "San Francisco": (37.7749, -122.4194),
    "San Diego": (32.7157, -117.1611),
    "San Jose": (37.3382, -121.8863),
    "Sacramento": (38.5816, -121.4944),
}

if "lat" not in st.session_state:
    st.session_state.lat = 34.0522
if "lon" not in st.session_state:
    st.session_state.lon = -118.2437


def apply_city_preset():
    chosen = st.session_state.city_preset
    if chosen != "Custom Coordinates":
        st.session_state.lat, st.session_state.lon = CITY_PRESETS[chosen]


with st.sidebar:
    st.markdown("### 🗺️ Location")
    st.selectbox(
        "City Preset",
        options=list(CITY_PRESETS.keys()),
        key="city_preset",
        on_change=apply_city_preset,
    )
    lat = st.number_input(
        "Latitude",
        min_value=32.0,
        max_value=42.0,
        step=0.0001,
        format="%.4f",
        key="lat",
    )
    lon = st.number_input(
        "Longitude",
        min_value=-124.5,
        max_value=-114.0,
        step=0.0001,
        format="%.4f",
        key="lon",
    )

    st.markdown("---")
    st.markdown("### 🏡 Property & Block Details")
    med_inc = st.number_input(
        "Median Household Income ($10k blocks)",
        min_value=0.5,
        max_value=15.0,
        value=3.87,
        step=0.1,
    )
    house_age = st.number_input(
        "Property Median Age (Years)",
        min_value=1.0,
        max_value=100.0,
        value=28.0,
        step=1.0,
    )
    rooms = st.number_input(
        "Total Rooms in Block",
        min_value=10.0,
        max_value=50000.0,
        value=2500.0,
        step=50.0,
    )
    bedrooms = st.number_input(
        "Total Bedrooms in Block",
        min_value=5.0,
        max_value=15000.0,
        value=500.0,
        step=10.0,
    )
    pop = st.number_input(
        "Block Population",
        min_value=10.0,
        max_value=50000.0,
        value=1400.0,
        step=50.0,
    )
    households = st.number_input(
        "Household Units in Block",
        min_value=5.0,
        max_value=20000.0,
        value=500.0,
        step=10.0,
    )

model, load_err = load_model()

if model is None:
    st.error(
        load_err
        or "Could not load the valuation model. Check that `numpy` and `scikit-learn` "
        "versions in `requirements.txt` match the environment used to save the model."
    )
else:
    col1, col2 = st.columns([1.35, 1.25])

    features = np.array([[lon, lat, house_age, rooms, bedrooms, pop, households, med_inc]])
    predicted_value = float(model.predict(features)[0])
    lower_bound = predicted_value * 0.92
    upper_bound = predicted_value * 1.08
    avg_rooms_per_hh = rooms / max(1.0, households)
    price_per_room = predicted_value / max(1.0, rooms)
    income_label = "Above Benchmark" if (med_inc * 10) > 38.0 else "Below Benchmark"
    age_label = "Established Area" if house_age > 25 else "Modern Area"

    with col1:
        st.markdown("### 🏷️ Estimated Value")
        card_html = f"""
<div class="premium-card">
<div class="valuation-label">Estimated Market Value</div>
<div class="valuation-price">${predicted_value:,.2f}</div>
<div class="range-badge">Estimated Range (±8%): ${lower_bound:,.2f} – ${upper_bound:,.2f}</div>
<div class="kpi-grid">
<div class="kpi-box">
<div class="kpi-box-val">${med_inc * 10:,.1f}k</div>
<div class="kpi-box-lbl">{income_label}</div>
</div>
<div class="kpi-box">
<div class="kpi-box-val">{house_age:.0f} Yrs</div>
<div class="kpi-box-lbl">{age_label}</div>
</div>
<div class="kpi-box">
<div class="kpi-box-val">{avg_rooms_per_hh:.1f}</div>
<div class="kpi-box-lbl">Rooms / Unit</div>
</div>
<div class="kpi-box">
<div class="kpi-box-val">${price_per_room:,.1f}</div>
<div class="kpi-box-lbl">Price / Room</div>
</div>
</div>
</div>
""".strip()
        st.markdown(card_html, unsafe_allow_html=True)

    card_slot = st.empty()
    map_slot = st.empty()

    with col1:
        st.markdown("### 🏷️ Estimated Value")
        with card_slot.container():
            st.markdown(card_html, unsafe_allow_html=True)

    with col2:
        st.markdown("### 📍 Neighborhood Map")
        with map_slot.container():
            m = folium.Map(location=[lat, lon], zoom_start=13)
            folium.CircleMarker(
                location=[lat, lon],
                radius=10,
                color="#064E3B",
                weight=3,
                fill=True,
                fill_color="#D97706",
                fill_opacity=0.95,
                popup=f"Estimated Value: ${predicted_value:,.2f} ({lat:.4f}, {lon:.4f})",
                tooltip=f"Estimated Value: ${predicted_value:,.2f}",
            ).add_to(m)
            st_folium(m, width="100%", height=420, returned_objects=[])


st.markdown(
    """
<div class="footer-text">
California Home Valuation Engine &copy; 2026 |
<a href="https://abdulmalik-ade.github.io/" target="_blank">Portfolio</a> |
<a href="https://www.linkedin.com/in/abdulmalik-tajudeen-86602b38b/" target="_blank">LinkedIn</a> |
<a href="https://github.com/abdulmalik-ade/" target="_blank">GitHub</a>
</div>
""".strip(),
    unsafe_allow_html=True,
)
