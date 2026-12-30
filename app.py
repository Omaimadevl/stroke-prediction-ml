import streamlit as st

st.title("Stroke Prediction System")

# User Inputs

age = st.text_input(
    "Age",
    placeholder="Enter age"
)

hypertension = st.selectbox(
    "Hypertension",
    ["No", "Yes"]
)

heart_disease = st.selectbox(
    "Heart Disease",
    ["No", "Yes"]
)

glucose = st.text_input(
    "Average Glucose Level",
    placeholder="Enter glucose level"
)

bmi = st.text_input(
    "BMI",
    placeholder="Enter BMI"
)

gender = st.selectbox(
    "Gender",
    ["Female", "Male"]
)

married = st.selectbox(
    "Ever Married",
    ["No", "Yes"]
)

work_type = st.selectbox(
    "Work Type",
    ["Private", "Self-employed", "Children"]
)

residence = st.selectbox(
    "Residence Type",
    ["Rural", "Urban"]
)

smoking = st.selectbox(
    "Smoking Status",
    ["Never Smoked", "Formerly Smoked", "Smokes"]
)

if st.button("Predict"):

    age = int(age)
    glucose = float(glucose)
    bmi = float(bmi)

    # Simple Risk Logic

    if (
        age >= 60
        or hypertension == "Yes"
        or heart_disease == "Yes"
        or glucose >= 180
        or bmi >= 35
    ):
        st.error("Stroke Risk Detected")

    else:
        st.success("No Stroke Risk Detected")
