# Agricultural Yield Prediction & Crop Intelligence System

## Project Overview
The Agricultural Yield Prediction & Crop Intelligence System uses machine learning to predict crop yield based on agricultural and environmental factors. It helps explore how rainfall, temperature, soil conditions, fertilizer usage, and other factors relate to crop productivity.

This project demonstrates an end-to-end data science workflow, including data analysis, preprocessing, machine learning, model evaluation, and interactive visualization.

## Objectives
- Analyze agricultural and environmental data.
- Identify factors influencing crop yield.
- Build and compare machine learning models.
- Predict agricultural yield using input features.
- Present insights through an interactive dashboard.

## Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Streamlit
- SQL
- Power BI

## Machine Learning Models
- Ridge Regression
- Random Forest Regressor
- Extra Trees Regressor
- Hist Gradient Boosting Regressor

## Project Structure
```text
Agricultural-Yield-Prediction/
├── data/
├── notebooks/
├── src/
├── sql/
├── outputs/
├── requirements.txt
└── README.md
```

## Installation and Execution

1. Clone the repository:
```bash
git clone https://github.com/YOUR-USERNAME/Agricultural-Yield-Prediction.git
```

2. Navigate to the project folder:
```bash
cd Agricultural-Yield-Prediction
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Train the machine learning models:
```bash
python src/train.py
```

5. Run the Streamlit application:
```bash
streamlit run src/app.py
```

## Model Evaluation
The project evaluates models using:
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)

## Dataset Disclaimer
The included dataset contains 6,500 synthetically generated demonstration records. It is intended for learning and project demonstration, not for making real-world agricultural decisions.

## Future Improvements
- Integrate real-world agricultural datasets.
- Include additional soil and climate features.
- Improve prediction accuracy.
- Develop a more comprehensive crop recommendation system.

## Author
**Vasanth**

GitHub: https://github.com/vasanths3259

LinkedIn: https://www.linkedin.com/in/vasanth-s-2087692b6/

Email: vasanths3259@gmail.com
