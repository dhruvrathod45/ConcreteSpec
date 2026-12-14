import streamlit as st
import joblib
import os
import pandas as pd

# Get the folder where app.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "concrete_model.pkl")

# Load the best trained model (Random Forest - R2 = 0.9128)
model = joblib.load(MODEL_PATH)

st.set_page_config(
    page_title="ConcreteX",
    page_icon="🏗️",
    layout="centered"
)

st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(135deg, #17202A 0%, #263238 100%);
        }
        .block-container {
            max-width: 860px;
            padding-top: 2.5rem;
            padding-bottom: 2rem;
        }
        h1, h2, h3, p, label, span {
            color: #EAF2F4;
        }
        .concretex-title {
            color: #F7FAFB;
            font-size: 3rem;
            font-weight: 750;
            letter-spacing: 0.02em;
            margin-bottom: 0.15rem;
        }
        .concretex-subtitle {
            color: #64D2DF;
            font-size: 1.15rem;
            font-weight: 600;
            margin-bottom: 0.5rem;
        }
        .concretex-description {
            color: #CBD6DA;
            line-height: 1.55;
            margin-bottom: 1rem;
        }
        .concretex-meta {
            color: #A9BBC1;
            font-size: 0.9rem;
        }
        div[data-testid="stNumberInput"] input {
            background-color: #F4F7F8;
            color: #1E2A30;
            border-radius: 8px;
        }
        div.stButton > button {
            background-color: #41BCCB;
            color: #102027;
            border: none;
            border-radius: 8px;
            font-weight: 700;
            padding-top: 0.65rem;
            padding-bottom: 0.65rem;
        }
        div.stButton > button:hover {
            background-color: #66CFDA;
            color: #102027;
        }
        .concretex-footer {
            color: #A9BBC1;
            text-align: center;
            font-size: 0.85rem;
            margin-top: 2.5rem;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown('<div class="concretex-title">ConcreteX</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="concretex-subtitle">AI-Based Concrete Strength Prediction System</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="concretex-description">'
    'Estimate concrete compressive strength from mixture proportions and curing age '
    'using a trained machine-learning model.'
    '</div>',
    unsafe_allow_html=True
)
st.markdown(
    f'<div class="concretex-meta">Developed and maintained by Dhruv Rathod · '
    f'Model: {type(model).__name__}</div>',
    unsafe_allow_html=True
)

st.divider()

st.subheader("Concrete Mix Analysis")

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

if st.button("Predict Compressive Strength", use_container_width=True):
    input_data = pd.DataFrame([[
        cement,
        slag,
        fly_ash,
        water,
        superplasticizer,
        coarse,
        fine,
        age
    ]], columns=[
        "Cement (component 1)(kg in a m^3 mixture)",
        "Blast Furnace Slag (component 2)(kg in a m^3 mixture)",
        "Fly Ash (component 3)(kg in a m^3 mixture)",
        "Water  (component 4)(kg in a m^3 mixture)",
        "Superplasticizer (component 5)(kg in a m^3 mixture)",
        "Coarse Aggregate  (component 6)(kg in a m^3 mixture)",
        "Fine Aggregate (component 7)(kg in a m^3 mixture)",
        "Age (day)"
    ])

    prediction = model.predict(input_data)

    st.success(f"### Predicted Concrete Strength: **{prediction[0]:.2f} MPa**")

    # Show feature importance if available
    if hasattr(model, 'feature_importances_'):
        with st.expander("📊 Feature Importances"):
            features = [
                "Cement", "Blast Furnace Slag", "Fly Ash", "Water",
                "Superplasticizer", "Coarse Aggregate", "Fine Aggregate", "Age"
            ]
            importance_df = pd.DataFrame({
                "Feature": features,
                "Importance": model.feature_importances_
            }).sort_values("Importance", ascending=False)
            st.bar_chart(importance_df.set_index("Feature"))

st.markdown(
    '<div class="concretex-footer">© 2026 ConcreteX | Dhruv Rathod</div>',
    unsafe_allow_html=True
)