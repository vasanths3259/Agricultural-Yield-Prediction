"""Train yield regression models and export Power BI-ready results."""
from pathlib import Path
import json, joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor, HistGradientBoostingRegressor
from sklearn.linear_model import Ridge

ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/"outputs"; OUT.mkdir(exist_ok=True)

def main():
    df=pd.read_csv(ROOT/"data"/"agricultural_yield.csv")
    df=df.drop_duplicates(subset="farm_id").copy()
    df["total_production_tons"]=df["area_hectares"]*df["yield_tons_per_hectare"]
    y=df["yield_tons_per_hectare"]
    X=df.drop(columns=["farm_id","district","yield_tons_per_hectare","total_production_tons"])
    numeric=X.select_dtypes(include="number").columns.tolist()
    categorical=X.select_dtypes(exclude="number").columns.tolist()
    prep=ColumnTransformer([
        ("num",Pipeline([("impute",SimpleImputer(strategy="median")),("scale",StandardScaler())]),numeric),
        ("cat",Pipeline([("impute",SimpleImputer(strategy="most_frequent")),
                         ("onehot",OneHotEncoder(handle_unknown="ignore"))]),categorical)
    ])
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42)
    models={
        "Ridge Regression":Ridge(alpha=1.0),
        "Random Forest":RandomForestRegressor(n_estimators=300,min_samples_leaf=2,random_state=42,n_jobs=-1),
        "Extra Trees":ExtraTreesRegressor(n_estimators=300,min_samples_leaf=2,random_state=42,n_jobs=-1),
        "Hist Gradient Boosting":HistGradientBoostingRegressor(max_iter=180,learning_rate=.08,random_state=42)
    }
    results=[]; fitted={}
    for name,est in models.items():
        pipe=Pipeline([("preprocess",prep),("model",est)])
        pipe.fit(Xtr,ytr); pred=pipe.predict(Xte)
        results.append({"model":name,"MAE":mean_absolute_error(yte,pred),
                        "RMSE":mean_squared_error(yte,pred)**.5,"R2":r2_score(yte,pred)})
        fitted[name]=pipe
    metrics=pd.DataFrame(results).sort_values("RMSE")
    metrics.to_csv(OUT/"model_comparison.csv",index=False)
    best_name=metrics.iloc[0]["model"]; best=fitted[best_name]
    joblib.dump(best,OUT/"best_yield_model.joblib")
    pred=best.predict(X)
    scored=df.copy()
    scored["predicted_yield_tons_per_hectare"]=pred.round(2)
    scored["actual_vs_predicted_error"]=(scored["yield_tons_per_hectare"]-pred).round(2)
    scored["total_production_tons"]=(scored["area_hectares"]*scored["yield_tons_per_hectare"]).round(2)
    scored.to_csv(OUT/"yield_predictions.csv",index=False)
    # Feature importance for tree-based models
    model=best.named_steps["model"]; names=best.named_steps["preprocess"].get_feature_names_out()
    if hasattr(model,"feature_importances_"):
        vals=model.feature_importances_
    elif hasattr(model,"coef_"):
        vals=np.abs(model.coef_)
    else: vals=np.zeros(len(names))
    pd.DataFrame({"feature":names,"importance":vals}).sort_values(
        "importance",ascending=False).to_csv(OUT/"feature_importance.csv",index=False)
    actual=yte; predicted=best.predict(Xte)
    plt.figure(figsize=(6,5)); plt.scatter(actual,predicted,alpha=.45)
    lim=max(actual.max(),predicted.max()); plt.plot([0,lim],[0,lim],"r--")
    plt.xlabel("Actual yield (tons/hectare)"); plt.ylabel("Predicted yield (tons/hectare)")
    plt.title(f"Actual vs Predicted - {best_name}"); plt.tight_layout()
    plt.savefig(OUT/"actual_vs_predicted.png",dpi=160); plt.close()
    summary={"best_model":best_name,"test_rows":int(len(Xte)),
             "MAE":float(metrics.iloc[0]["MAE"]),"RMSE":float(metrics.iloc[0]["RMSE"]),
             "R2":float(metrics.iloc[0]["R2"]),"dataset":"synthetic demonstration data"}
    (OUT/"run_summary.json").write_text(json.dumps(summary,indent=2))
    print(metrics.to_string(index=False)); print("Best model:",best_name)
    print("Files exported to",OUT)
if __name__=="__main__": main()
