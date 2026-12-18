"""Interactive crop yield estimation app."""
from pathlib import Path
import joblib, pandas as pd, streamlit as st
ROOT=Path(__file__).resolve().parents[1]; MODEL=ROOT/"outputs"/"best_yield_model.joblib"
st.set_page_config(page_title="Crop Yield Intelligence",page_icon="🌱",layout="wide")
st.title("Agricultural Yield Prediction & Crop Intelligence")
st.write("Estimate crop yield from climate, soil and farm-management inputs.")
if not MODEL.exists():
    st.error("Model file not found. Run `python src/train.py` first."); st.stop()
model=joblib.load(MODEL)
with st.form("yield_form"):
    c1,c2,c3=st.columns(3)
    with c1:
        state=st.selectbox("State",["Tamil Nadu","Punjab","Maharashtra","Uttar Pradesh","Karnataka","Andhra Pradesh","West Bengal","Gujarat"])
        crop=st.selectbox("Crop",["Rice","Wheat","Maize","Cotton","Sugarcane","Groundnut","Millet","Soybean"])
        season=st.selectbox("Season",["Kharif","Rabi","Zaid"])
        soil=st.selectbox("Soil type",["Alluvial","Black","Red","Laterite","Sandy"])
    with c2:
        irrigation=st.selectbox("Irrigation type",["Rainfed","Canal","Drip","Sprinkler"])
        area=st.number_input("Farm area (hectares)",.1,500.0,2.0)
        rainfall=st.number_input("Annual rainfall (mm)",0.0,4000.0,850.0)
        temp=st.number_input("Average temperature (°C)",-5.0,55.0,27.0)
        humidity=st.slider("Humidity (%)",0,100,65)
    with c3:
        ph=st.number_input("Soil pH",3.0,10.0,6.5)
        N=st.number_input("Nitrogen (kg/ha)",0.0,300.0,95.0)
        P=st.number_input("Phosphorus (kg/ha)",0.0,250.0,48.0)
        K=st.number_input("Potassium (kg/ha)",0.0,250.0,52.0)
        fert=st.number_input("Fertilizer (kg/ha)",0.0,1000.0,145.0)
        pest=st.number_input("Pesticide (kg/ha)",0.0,500.0,35.0)
    submitted=st.form_submit_button("Predict crop yield")
if submitted:
    x=pd.DataFrame([{"state":state,"crop":crop,"season":season,"soil_type":soil,
        "irrigation_type":irrigation,"area_hectares":area,"annual_rainfall_mm":rainfall,
        "average_temperature_c":temp,"humidity_percent":humidity,"soil_ph":ph,
        "nitrogen_kg_ha":N,"phosphorus_kg_ha":P,"potassium_kg_ha":K,
        "fertilizer_kg_ha":fert,"pesticide_kg_ha":pest}])
    estimate=max(0,float(model.predict(x)[0]))
    st.metric("Estimated yield",f"{estimate:.2f} tons/hectare")
    st.metric("Estimated total production",f"{estimate*area:.2f} tons")
    st.info("This is an educational model estimate using synthetic demonstration data. It is not agronomic advice.")
