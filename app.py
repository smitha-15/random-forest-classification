import streamlit as st
import numpy as np
from sklearn.ensemble import RandomForestClassifier

st.title("📊 Student Pass/Fail Prediction (Random Forest)")

st.write("Enter details to predict result")

# Inputs
study_hours = st.number_input("Study Hours per Day", min_value=0)
attendance = st.number_input("Attendance (%)", min_value=0, max_value=100)
marks = st.number_input("Internal Marks", min_value=0, max_value=100)

# Dummy dataset (for demo)
X = np.array([
    [2, 60, 50],
    [5, 80, 70],
    [1, 40, 30],
    [6, 90, 85],
    [3, 70, 60],
    [4, 75, 65]
])

y = np.array([0, 1, 0, 1, 1, 1])  # 0 = Fail, 1 = Pass

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Predict
if st.button("Predict"):
    input_data = np.array([[study_hours, attendance, marks]])
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Result: Pass ✅")
    else:
        st.error("Result: Fail ❌")
