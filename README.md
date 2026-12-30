# Stroke Prediction System

A machine learning project that predicts stroke risk from patient health data, comparing **Random Forest** and **SVM** classifiers, with a Streamlit prototype interface.

## About the project

- **Dataset:** Healthcare Stroke Prediction dataset (Kaggle) — 5,110 records, 12 columns. Target: `stroke`.
- **Features:** age, gender, hypertension, heart disease, marital status, work type, residence type, average glucose level, BMI, smoking status.
- **Preprocessing:** 201 missing BMI values filled with the median (28.1), ID column dropped, categorical features one-hot encoded (`pd.get_dummies(..., drop_first=True)`). Outliers were kept, as they may represent real medical conditions.
- **Split:** 80/20 train/test, `random_state=42`.
- **Models:** Random Forest and SVM (with `StandardScaler` before SVM only). Both are supervised binary classifiers.
- **Tuning:** `GridSearchCV` on Random Forest (`n_estimators` 50/100, `max_depth` 5/10/None, `cv=3`). Best: `n_estimators=50`, `max_depth=5`. Tuning did not improve accuracy.

## Results

| Model | Accuracy |
|---|---|
| Random Forest | 93.93% |
| SVM | 93.93% |
| Tuned Random Forest | 93.93% |

Random Forest ROC-AUC: **0.805**. It was selected as the final model: robust, handles complex relationships, and needs no feature scaling.

## Honest limitation

Accuracy is high, but **stroke recall is 0** (precision/recall/F1 for the stroke class are all 0.00; test support was 960 non-stroke vs 62 stroke). This is caused by severe class imbalance: the model predicts the majority class. Planned improvements: **SMOTE, class weights, and threshold adjustment**.

## App status

The trained model is saved with Joblib. The current Streamlit app is a **prototype interface using simple risk rules** (age ≥ 60, hypertension, heart disease, glucose ≥ 180, or BMI ≥ 35). Connecting the saved Random Forest model directly to the app is the next step.

## Tech stack

Python · scikit-learn · pandas · Jupyter · Streamlit

## Author

Omaima Humaid Al Muqrashi — Software Engineering student, UTAS Ibri, Oman.
