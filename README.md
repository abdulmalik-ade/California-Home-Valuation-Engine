# 🏠 California Home Valuation Engine

An interactive real estate valuation web application built with Streamlit and Scikit-Learn. It uses a trained Random Forest Regressor model to estimate property values across California block groups from geographic and socio-demographic inputs.

---

## 🚀 Project Overview

Users and real estate agents can enter property attributes in the sidebar, view selected coordinates on an interactive map, and get real-time property value estimates while keeping complex model metrics out of the end-user view.

![California Home Valuation Engine](California%20Home%20page.png)

### Key Features
* **Streamlined Interface**: Clean layout focused on valuation outputs without overwhelming end users with technical jargon.
* **Interactive Map View**: Plots and visualizes chosen geographical coordinates directly in the app.
* **Real-Time Pricing Estimates**: Updates predicted home values as input parameters change.

![Map View](map.png)

---

## 🛠️ Model Performance

* **Algorithm**: Random Forest Regressor
* **Dataset**: 17,000+ California residential records
* **Validation R² Score**: `82.28%`
* **Validation RMSE**: `$49,414.55`

---

## 💻 Local Installation & Setup

### 1. Clone or Download the Repository
Clone the repository and make sure `app.py` and `california_housing_rf.joblib` are in the project directory:
```bash
git clone [https://github.com/abdulmalik-ade/California-Home-Valuation-Engine.git](https://github.com/abdulmalik-ade/California-Home-Valuation-Engine.git)
cd California-Home-Valuation-Engine
