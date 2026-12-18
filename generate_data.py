"""Generate the reproducible synthetic agriculture dataset."""
from pathlib import Path
import numpy as np
import pandas as pd

def main():
    rng=np.random.default_rng(2026); n=6500
    states=["Tamil Nadu","Punjab","Maharashtra","Uttar Pradesh","Karnataka","Andhra Pradesh","West Bengal","Gujarat"]
    crops=["Rice","Wheat","Maize","Cotton","Sugarcane","Groundnut","Millet","Soybean"]
    seasons=["Kharif","Rabi","Zaid"]
    state=rng.choice(states,n); crop=rng.choice(crops,n,p=[.20,.14,.15,.12,.10,.10,.10,.09])
    season=rng.choice(seasons,n,p=[.48,.38,.14])
    soil=rng.choice(["Alluvial","Black","Red","Laterite","Sandy"],n,p=[.30,.22,.23,.10,.15])
    rain=np.clip(rng.normal(850,320,n),150,2200); temp=np.clip(rng.normal(27,4.5,n),12,42)
    humidity=np.clip(rng.normal(64,13,n),20,98); ph=np.clip(rng.normal(6.6,.8,n),4.2,8.8)
    N=np.clip(rng.normal(95,28,n),20,180); P=np.clip(rng.normal(48,18,n),5,120)
    K=np.clip(rng.normal(52,20,n),5,130); fert=np.clip(rng.normal(145,55,n),20,350)
    pest=np.clip(rng.normal(35,18,n),0,110)
    irrigation=rng.choice(["Rainfed","Canal","Drip","Sprinkler"],n,p=[.38,.30,.18,.14])
    area=np.clip(rng.lognormal(2.3,.8,n),.3,120).round(2)
    base={"Rice":4.2,"Wheat":3.5,"Maize":4.8,"Cotton":2.1,"Sugarcane":68,"Groundnut":1.8,"Millet":1.6,"Soybean":2.4}
    soil_adj={"Alluvial":.25,"Black":.35,"Red":-.05,"Laterite":-.18,"Sandy":-.35}
    irr_adj={"Rainfed":-.55,"Canal":.15,"Drip":.35,"Sprinkler":.22}
    y=[]
    for i in range(n):
        re=1-min(abs(rain[i]-(1100 if crop[i] in ["Rice","Sugarcane"] else 750))/1800,.55)
        te=1-min(abs(temp[i]-(27 if crop[i] in ["Rice","Maize","Cotton"] else 23))/35,.45)
        nutrient=.72+.0015*N[i]+.0012*P[i]+.0009*K[i]
        management=1+irr_adj[irrigation[i]]+.08*(fert[i]-140)/140-.0015*pest[i]
        y.append(max(.2,base[crop[i]]*re*te*nutrient*management*(1+soil_adj[soil[i]])*rng.normal(1,.12)))
    data=pd.DataFrame({
        "farm_id":[f"FARM{i:05d}" for i in range(1,n+1)],"state":state,
        "district":[f"{s.split()[0]}_District_{rng.integers(1,9)}" for s in state],
        "crop":crop,"season":season,"soil_type":soil,"irrigation_type":irrigation,
        "area_hectares":area,"annual_rainfall_mm":rain.round(1),
        "average_temperature_c":temp.round(1),"humidity_percent":humidity.round(1),
        "soil_ph":ph.round(2),"nitrogen_kg_ha":N.round(1),"phosphorus_kg_ha":P.round(1),
        "potassium_kg_ha":K.round(1),"fertilizer_kg_ha":fert.round(1),
        "pesticide_kg_ha":pest.round(1),"yield_tons_per_hectare":np.round(y,2)})
    for col in ["soil_ph","humidity_percent","phosphorus_kg_ha"]:
        data.loc[rng.choice(n,30,replace=False),col]=np.nan
    out=Path(__file__).resolve().parents[1]/"data"/"agricultural_yield.csv"
    data.to_csv(out,index=False); print(f"Saved {len(data)} rows to {out}")
if __name__=="__main__": main()
