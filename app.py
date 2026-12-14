import streamlit as st
import joblib
import os
import numpy as np

# Get the folder where app.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "concrete_model.pkl")

# Load the best trained model (Random Forest - R2 = 0.9128)
model = joblib.load(MODEL_PATH)

st.set_page_config(
    page_title="Concrete Strength Predictor",
    page_icon="🏗️",
    layout="centered"
)

st.title("🏗️ Concrete Strength Prediction")
st.markdown(
    f"**Model:** `{type(model).__name__}` | "
    f"Best model selected from 8 algorithms based on R² Score"
)

st.divider()

col1, col2 = st.columns(2)

with col1:
    cement = st.number_input("Cement (kg/m³)", min_value=0.0, format="%.2f")
    slag = st.number_input("Blast Furnace Slag (kg/m³)", min_value=0.0, format="%.2f")
    fly_ash = st.number_input("Fly Ash (kg/m³)", min_value=0.0, format="%.2f")
    water = st.number_input("Water (kg/m³)", min_value=0.0, format="%.2f")

with col2:
    superplasticizer = st.number_input("Superplasticizer (kg/m³)", min_value=0.0, format="%.2f")
    coarse = st.number_input("Coarse Aggregate (kg/m³)", min_value=0.0, format="%.2f")
    fine = st.number_input("Fine Aggregate (kg/m³)", min_value=0.0, format="%.2f")
    age = st.number_input("Age (Days)", min_value=1, value=28)

st.divider()

if st.button("🔮 Predict Strength", use_container_width=True):
    input_data = np.array([[
        cement,
        slag,
        fly_ash,
        water,
        superplasticizer,
        coarse,
        fine,
        age
    ]])

    prediction = model.predict(input_data)

    st.success(f"### Predicted Concrete Strength: **{prediction[0]:.2f} MPa**")

    # Show feature importance if available
    if hasattr(model, 'feature_importances_'):
        with st.expander("📊 Feature Importances"):
            import pandas as pd
            features = [
                "Cement", "Blast Furnace Slag", "Fly Ash", "Water",
                "Superplasticizer", "Coarse Aggregate", "Fine Aggregate", "Age"
            ]
            importance_df = pd.DataFrame({
                "Feature": features,
                "Importance": model.feature_importances_
            }).sort_values("Importance", ascending=False)
            st.bar_chart(importance_df.set_index("Feature"))