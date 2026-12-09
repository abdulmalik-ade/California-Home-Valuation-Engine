%%writefile app.py
import streamlit as st
import joblib
import numpy as np
import pandas as pd
import pydeck as pdk

# Configure premium page layout
st.set_page_config(
    page_title="California Home Valuation Engine",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject Custom Luxury Real Estate Styles
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

        /* Apply custom font family to whole page */
        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', sans-serif;
            background-color: #F8F9FA;
            color: #0F172A;
        }

        .main {
            background-color: #F8F9FA;
        }

        /* Elegant Architectural Hero Header */
        .hero-banner {
            background: linear-gradient(135deg, #064E3B 0%, #0F4C5C 100%);
            padding: 3rem 2rem;
            border-radius: 20px;
            color: white;
            text-align: center;
            margin-bottom: 2rem;
            box-shadow: 0 12px 30px rgba(6, 78, 59, 0.15);
            border-bottom: 4px solid #D97706;
        }
        .hero-banner h1 {
            font-size: 2.85rem !important;
            font-weight: 800 !important;
            margin: 0 0 0.5rem 0 !important;
            letter-spacing: -1px;
            color: #FFFFFF !important;
        }
        .hero-banner p {
            font-size: 1.15rem;
            font-weight: 300;
            margin: 0;
            color: #E6F4EA;
            letter-spacing: 0.5px;
        }

        /* Premium White Cards with Subtle Drop Shadows */
        .premium-card {
            background-color: #FFFFFF;
            border-radius: 16px;
            padding: 2.25rem;
            border: 1px solid #E2E8F0;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.03);
            margin-bottom: 1.5rem;
        }

        /* Top Border Accents */
        .accent-emerald {
            border-top: 5px solid #064E3B;
        }
        .accent-gold {
            border-top: 5px solid #D97706;
        }

        /* Hero Valuation Price Styling */
        .valuation-label {
            text-transform: uppercase;
            font-size: 0.85rem;
            font-weight: 700;
            color: #64748B;
            letter-spacing: 2px;
            margin-bottom: 0.5rem;
        }
        .valuation-price {
            font-size: 3.5rem;
            font-weight: 800;
            color: #064E3B;
            margin: 0;
            letter-spacing: -2px;
            line-height: 1.1;
            font-variant-numeric: tabular-nums;
        }
        
        /* Luxury Range Badges */
        .range-badge {
            display: inline-block;
            background-color: #E6F4EA;
            color: #064E3B;
            padding: 0.4rem 0.8rem;
            border-radius: 30px;
            font-size: 0.9rem;
            font-weight: 600;
            margin-top: 0.75rem;
            border: 1px solid #A7F3D0;
        }

        /* Metric KPI Row Layout */
        .kpi-row {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 1rem;
            margin-top: 1.5rem;
        }
        .kpi-box {
            background-color: #F8F9FA;
            border-radius: 12px;
            padding: 1.25rem;
            border: 1px solid #E2E8F0;
            text-align: center;
        }
        .kpi-box-val {
            font-size: 1.3rem;
            font-weight: 700;
            color: #1E293B;
        }
        .kpi-box-lbl {
            font-size: 0.75rem;
            color: #64748B;
            text-transform: uppercase;
            font-weight: 600;
            letter-spacing: 1px;
            margin-top: 0.25rem;
        }

        /* Designer Footer */
        .footer-text {
            text-align: center;
            font-size: 0.85rem;
            color: #64748B;
            margin-top: 3rem;
            padding-top: 1.5rem;
            border-top: 1px solid #E2E8F0;
        }
        .footer-text a {
            color: #064E3B;
            text-decoration: none;
            font-weight: 600;
        }
        .footer-text a:hover {
            color: #D97706;
        }
    </style>
""", unsafe_allow_html=True)

# Helper to load trained compressed model safely
@st.cache_resource
def load_model():
    try:
        return joblib.load('california_housing_rf_compressed.joblib')
    except Exception:
        try:
            return joblib.load('california_housing_rf.joblib')
        except Exception as e:
            st.error(f"Could not load the predictive model: {e}")
            return None

model = load_model()

# Main Header Block
st.markdown("""
    <div class='hero-banner'>
        <h1>🏠 California Home Valuation Engine</h1>
        <p>Instant Machine Learning Residential Evaluations & Live Cartographical Analytics</p>
    </div>
""", unsafe_allow_html=True)

# Define City Presets
CITY_PRESETS = {
    "Custom Coordinates": {"lat": 34.0522, "lon": -118.2437},
    "Los Angeles": {"lat": 34.0522, "lon": -118.2437},
    "San Francisco": {"lat": 37.7749, "lon": -122.4194},
    "San Diego": {"lat": 32.7157, "lon": -117.1611},
    "San Jose": {"lat": 37.3382, "lon": -121.8863},
    "Sacramento": {"lat": 38.5816, "lon": -121.4944}
}

# Sidebar Inputs (Soft Warm Slate panel)
with st.sidebar:
    st.markdown("### 🗺️ Geographical Context")
    
    # Presets selectbox
    selected_preset = st.selectbox(
        "Location Preset / City",
        options=list(CITY_PRESETS.keys()),
        index=0,
        help="Selecting a city preset automatically fills matching coordinates."
    )
    
    preset_coords = CITY_PRESETS[selected_preset]
    
    # Lat & Lon inputs with 4 decimal places
    lat = st.number_input(
        "Latitude", 
        min_value=32.0, max_value=42.0, 
        value=preset_coords["lat"], 
        step=0.0001, 
        format="%.4f"
    )
    lon = st.number_input(
        "Longitude", 
        min_value=-124.5, max_value=-114.0, 
        value=preset_coords["lon"], 
        step=0.0001, 
        format="%.4f"
    )
    
    st.markdown("--- ")
    st.markdown("### 🛠️ Property Specifications")
    
    med_inc = st.number_input(
        "Median Household Income ($10k blocks)",
        min_value=0.5, max_value=15.0, value=3.87,
        step=0.1,
        help="Average household income for this residential block group."
    )
    house_age = st.number_input(
        "Property Median Age (Years)",
        min_value=1.0, max_value=100.0, value=28.0,
        step=1.0,
        help="Median age of homes in this immediate area."
    )
    rooms = st.number_input(
        "Total Rooms in Block",
        min_value=10.0, max_value=50000.0, value=2500.0,
        step=50.0,
        help="Total cumulative rooms present in the surrounding block."
    )
    bedrooms = st.number_input(
        "Total Bedrooms in Block",
        min_value=5.0, max_value=15000.0, value=500.0,
        step=10.0,
        help="Total cumulative bedrooms present in the surrounding block."
    )
    pop = st.number_input(
        "Block Population",
        min_value=10.0, max_value=50000.0, value=1400.0,
        step=50.0,
        help="Total number of residents residing inside the neighborhood block group."
    )
    households = st.number_input(
        "Household Units in Block",
        min_value=5.0, max_value=20000.0, value=500.0,
        step=10.0,
        help="Total number of unique households residing inside the block."
    )

    # Small Sidebar Signature
    st.markdown("""
        <div style='text-align: center; margin-top: 3rem; font-size: 0.8rem; color:#64748B;'>
            Crafted by <a href='#' style='color:#064E3B; font-weight:600;'>Abdulmalik Tajudeen</a>
        </div>
    """, unsafe_allow_html=True)

# Main Panel
if model is not None:
    col1, col2 = st.columns([1.4, 1.2])

    with col1:
        st.markdown("### 🏷️ Estimated Value Assessment")
        
        # Prepare feature vector for model prediction
        features = np.array([[lon, lat, house_age, rooms, bedrooms, pop, households, med_inc]])
        predicted_value = model.predict(features)[0]

        # Bounds Calculations
        lower_bound = predicted_value * 0.92
        upper_bound = predicted_value * 1.08
        avg_rooms_per_hh = rooms / max(1, households)
        price_per_room = predicted_value / max(1, rooms)

        # Benchmark comparisons
        income_comparison = "Above Benchmark" if (med_inc * 10) > 38.0 else "Below Benchmark"
        age_tier = "Established Area" if house_age > 25 else "Modern Area"

        # Hero Valuation Display Block
        st.markdown(f"""
            <div class='premium-card accent-emerald'>
                <div class='valuation-label'>Estimated Market Value</div>
                <div class='valuation-price'>${predicted_value:,.2f}</div>
                <div class='range-badge'>Confidence Interval (±8%): ${lower_bound:,.2f} &ndash; ${upper_bound:,.2f}</div>
                
                <div class='kpi-row'>
                    <div class='kpi-box'>
                        <div class='kpi-box-val'>${med_inc*10:,.1f}k</div>
                        <div class='kpi-box-lbl'>{income_comparison}</div>
                    </div>
                    <div class='kpi-box'>
                        <div class='kpi-box-val'>{house_age:.0f} Yrs</div>
                        <div class='kpi-box-lbl'>{age_tier}</div>
                    </div>
                    <div class='kpi-box'>
                        <div class='kpi-box-val'>{avg_rooms_per_hh:.1f}</div>
                        <div class='kpi-box-lbl'>Rooms / Unit</div>
                    </div>
                    <div class='kpi-box'>
                        <div class='kpi-box-val'>${price_per_room:,.1f}</div>
                        <div class='kpi-box-lbl'>Price per Room</div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("### 🗺️ Neighborhood Context")
        
        # Create interactive PyDeck plot highlighting the coordinate
        map_df = pd.DataFrame({
            'lat': [lat],
            'lon': [lon],
            'value_str': [f"Valuation: ${predicted_value:,.2f}"]
        })
        
        view_state = pdk.ViewState(
            latitude=lat,
            longitude=lon,
            zoom=13,
            pitch=0
        )
        
        # Highlight properties map pin layer
        layer = pdk.Layer(
            'ScatterplotLayer',
            data=map_df,
            get_position='[lon, lat]',
            get_color='[217, 119, 6]',  # Warm Terracotta Highlight
            get_radius=180,
            pickable=True,
            opacity=0.95,
            stroked=True,
            filled=True,
            line_width_min_pixels=3,
            get_line_color='[6, 78, 59]'  # Emerald Forest Border
        )
        
        tooltip_config = {
            "html": "<b>Location Evaluation</b><br>{value_str}",
            "style": {"backgroundColor": "#064E3B", "color": "white", "borderRadius": "8px"}
        }

        st.pydeck_chart(pdk.Deck(
            layers=[layer],
            initial_view_state=view_state,
            map_style='mapbox://styles/mapbox/light-v11', # Beautiful bright map tiles
            tooltip=tooltip_config
        ))

# Editorial footer
st.markdown("""
    <div class='footer-text'>
        California Home Valuation Engine &copy; 2025 | Developed by 
        <a href='https://abdulmalik-ade.github.io/' target='_blank'>Abdulmalik Tajudeen</a> | 
        <a href='https://www.linkedin.com/in/abdulmalik-tajudeen-86602b38b/' target='_blank'>LinkedIn</a> | 
        <a href='https://github.com/abdulmalik-ade/' target='_blank'>GitHub</a>
    </div>
""", unsafe_allow_html=True)
