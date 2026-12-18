CREATE DATABASE IF NOT EXISTS agriculture_db;
USE agriculture_db;

CREATE TABLE IF NOT EXISTS agricultural_yield (
  farm_id VARCHAR(20) PRIMARY KEY,
  state VARCHAR(50), district VARCHAR(80), crop VARCHAR(30), season VARCHAR(20),
  soil_type VARCHAR(30), irrigation_type VARCHAR(30),
  area_hectares DECIMAL(10,2), annual_rainfall_mm DECIMAL(10,1),
  average_temperature_c DECIMAL(5,1), humidity_percent DECIMAL(5,1),
  soil_ph DECIMAL(4,2), nitrogen_kg_ha DECIMAL(8,1),
  phosphorus_kg_ha DECIMAL(8,1), potassium_kg_ha DECIMAL(8,1),
  fertilizer_kg_ha DECIMAL(8,1), pesticide_kg_ha DECIMAL(8,1),
  yield_tons_per_hectare DECIMAL(10,2)
);

-- Import data/agricultural_yield.csv using MySQL Workbench Table Data Import Wizard.
SELECT crop, COUNT(*) AS farm_count,
       ROUND(AVG(yield_tons_per_hectare),2) AS avg_yield
FROM agricultural_yield GROUP BY crop ORDER BY avg_yield DESC;

SELECT state, crop, ROUND(AVG(yield_tons_per_hectare),2) AS avg_yield
FROM agricultural_yield GROUP BY state,crop ORDER BY state,avg_yield DESC;

SELECT irrigation_type, COUNT(*) AS farms,
       ROUND(AVG(yield_tons_per_hectare),2) AS avg_yield
FROM agricultural_yield GROUP BY irrigation_type ORDER BY avg_yield DESC;

SELECT soil_type, ROUND(AVG(soil_ph),2) AS avg_soil_ph,
       ROUND(AVG(yield_tons_per_hectare),2) AS avg_yield
FROM agricultural_yield GROUP BY soil_type;

SELECT season, ROUND(AVG(annual_rainfall_mm),1) AS avg_rainfall,
       ROUND(AVG(yield_tons_per_hectare),2) AS avg_yield
FROM agricultural_yield GROUP BY season;
