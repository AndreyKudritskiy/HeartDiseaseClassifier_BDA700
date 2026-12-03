import joblib
import pandas as pd
import streamlit as st

st.title("Simple heart disease classifier app for BDA700")

model = joblib.load("HeartDiseaseClassifier.joblib")

sex = st.selectbox("Sex (1 = male, 0 = female)", [1, 0])
cp = st.selectbox("Chest pain type (1 = typical angina, 2 = atypical angina, 3 = non-anginal pain, 4 = asymptomatic)", [1, 2, 3, 4])
trestbps = st.number_input("Resting blood pressure (mm Hg)", value=130)
thalach = st.number_input("Maximum heart rate achieved", value=150)
exang = st.selectbox("Exercise induced angina (1 = yes, 0 = no)", [1, 0])
oldpeak = st.number_input("ST depression induced by exercise relative to rest", value=0.8)
slope = st.selectbox("Slope of peak exercise ST segment (1 = upsloping, 2 = flat, 3 = downsloping)", [1, 2, 3])
ca = st.selectbox("Number of major vessels colored by fluoroscopy", [0, 1, 2, 3])
thal = st.selectbox("Thal (3 = normal, 6 = fixed defect, 7 = reversible defect)", [3, 6, 7])

if st.button("Predict"):
    X = pd.DataFrame([{
        "sex": sex, "cp": cp, "trestbps": trestbps, "thalach": thalach, "exang": exang,
        "oldpeak": oldpeak, "slope": slope, "ca": ca, "thal": thal,
    }]).astype(float)

    prediction = model.predict(X)[0]
    probability = model.predict_proba(X)[0, 1]

    if prediction == 1:
        st.write(f"Heart disease likely ({probability:.0%})")
    else:
        st.write(f"No heart disease ({probability:.0%})")