#  California Home Valuation Engine

An interactive real estate valuation web application built with **Streamlit**, **Scikit-Learn**, **Folium**, and **streamlit-folium**. It uses a trained **Random Forest Regressor** (`california_housing_rf_compressed.joblib`) to estimate residential property values across California block groups from geographic coordinates and block-level housing features.

---

##  Overview

Users and real estate analysts can select a California city preset or enter custom coordinates and property/block inputs in the sidebar, view an interactive neighborhood map, and inspect estimated market value alongside derived valuation metrics.

![California Home Valuation Engine](California%20Home%20page.png)

### Key Features
* **Direct Numeric Inputs & City Presets**: Enter exact values via numeric inputs or jump to preset California cities (*Los Angeles*, *San Francisco*, *San Diego*, *San Jose*, *Sacramento*, or *Custom Coordinates*).
* **Interactive Neighborhood Map**: Displays a Folium map centered on the selected latitude and longitude with a highlighted location marker and value tooltip.
* **Valuation & Block Metrics**: Shows estimated market value, an ±8% range indicator, median household income context, home age, rooms per household unit, and estimated price per room.

![Neighborhood Map](map.png)

---

##  Model Performance

* **Algorithm**: Random Forest Regressor (`california_housing_rf_compressed.joblib`)
* **Training Data**: 17,000+ California residential records
* **Validation R² Score**: `82.28%`
* **Validation RMSE**: `$49,414.55`

---

##  Repository Structure

* `app.py` — Streamlit application, prediction pipeline, valuation card, and Folium map
* `california_housing_rf_compressed.joblib` — Compressed trained Random Forest Regressor model
* `requirements.txt` — Python package dependencies
* `.streamlit/config.toml` — Streamlit theme configuration
* `California Home page.png` & `map.png` — Application and map screenshots


[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/YOUR-LINKEDIN-USERNAME)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:your.email@example.com)
[![Portfolio](https://img.shields.io/badge/Portfolio-000000?style=for-the-badge&logo=About.me&logoColor=white)](https://yourportfolio.com)
