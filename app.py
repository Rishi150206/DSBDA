import streamlit as st
import numpy as np
import pickle

# Load trained model
model = pickle.load(open('model.pkl', 'rb'))

# Title
st.title("Graduate Admission Prediction System")

st.write("Enter student details to predict admission chances")
st.caption("*Fill all fields carefully. Values must be within specified ranges.")


gre = st.text_input("GRE Score", placeholder="Enter value (260–340)")

if gre:
    try:
        gre_val = int(gre)
        if gre_val < 260 or gre_val > 340:
            st.warning("GRE should be between 260 and 340")
    except:
        st.warning("Please enter a valid number")
        
        
toefl = st.text_input("TOEFL Score", placeholder="Enter value (0–120)")

if toefl:
    try:
        val = int(toefl)
        if val < 0 or val > 120:
            st.warning("TOEFL should be between 0 and 120")
    except:
        st.warning("Please enter a valid number")
        
        
cgpa = st.text_input("CGPA", placeholder="Enter value (0–10)")

if cgpa:
    try:
        val = float(cgpa)
        if val < 0 or val > 10:
            st.warning("CGPA should be between 0 and 10")
    except:
        st.warning("Please enter a valid number")
        

rating = st.text_input("University Rating", placeholder="Enter value (1–5)")

if rating:
    try:
        val = float(rating)
        if val < 1 or val > 5:
            st.warning("Rating should be between 1 and 5")
    except:
        st.warning("Please enter a valid number")
        
        
sop = st.text_input("SOP Strength", placeholder="Enter value (1–5)")

if sop:
    try:
        val = float(sop)
        if val < 1 or val > 5:
            st.warning("SOP should be between 1 and 5")
    except:
        st.warning("Please enter a valid number")
        
        
lor = st.text_input("LOR Strength", placeholder="Enter value (1–5)")

if lor:
    try:
        val = float(lor)
        if val < 1 or val > 5:
            st.warning("LOR should be between 1 and 5")
    except:
        st.warning("Please enter a valid number")
        

research = st.selectbox("Research Experience", ["Select", "No", "Yes"])

# Convert categorical input
research_val = 1 if research == "Yes" else 0

# Predict button
if st.button("Predict Admission Chance"):
    try:
        gre = int(gre)
        toefl = int(toefl)
        cgpa = float(cgpa)
        rating = int(rating)
        sop = float(sop)
        lor = float(lor)

        if research == "Select":
            st.error("Please select Research Experience")
            st.stop()

        research_val = 1 if research == "Yes" else 0

        # Validate ranges
        if not (260 <= gre <= 340):
            st.error("GRE must be between 260 and 340")
            st.stop()

        if not (0 <= toefl <= 120):
            st.error("TOEFL must be between 0 and 120")
            st.stop()

        if not (0 <= cgpa <= 10):
            st.error("CGPA must be between 0 and 10")
            st.stop()

        input_data = np.array([[gre, toefl, rating, sop, lor, cgpa, research_val]])
        prediction = model.predict(input_data)[0]

        st.success(f"Predicted Chance: {round(prediction * 100, 2)}%")

        if prediction >= 0.8:
            st.info("Category: Safe")
        elif prediction >= 0.6:
            st.warning("Category: Moderate")
        else:
            st.error("Category: Ambitious")

    except:
        st.error("Please enter valid numeric values in all fields")