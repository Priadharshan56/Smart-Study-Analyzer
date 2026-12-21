
import streamlit as st
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Website settings
st.set_page_config(
    page_title="Smart Study Analyzer",
    page_icon="📚",
    layout="wide"
)

# Read dataset
data = pd.read_csv("students.csv")

# Website heading
st.title("📚 Smart Study Pattern Analyzer")
st.write("Analyse your study habits and predict your performance.")

st.divider()

# Performance categories
def get_performance(marks):
    if marks >= 80:
        return "Excellent"
    elif marks >= 50:
        return "Average"
    else:
        return "Needs Improvement"

data["Performance"] = data["Marks"].apply(get_performance)

# Dashboard information
st.subheader("📊 Student Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Total Students", len(data))
col2.metric("Average Marks", round(data["Marks"].mean(), 2))
col3.metric("Average Study Hours", round(data["Study_Hours"].mean(), 2))

st.divider()

# Student dataset
st.subheader("Student Information")
st.dataframe(data, use_container_width=True)

# Charts
st.subheader("📈 Study Analysis")

col1, col2 = st.columns(2)

with col1:
    st.write("Study Hours")
    st.bar_chart(data.set_index("Name")["Study_Hours"])

with col2:
    st.write("Student Marks")
    st.bar_chart(data.set_index("Name")["Marks"])

st.divider()

# Machine Learning model
st.subheader("🤖 Performance Prediction")

X = data[["Study_Hours", "Attendance"]]
y = data["Performance"]

model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X, y)

# User inputs
hours = st.number_input(
    "Enter your daily study hours",
    min_value=0.0,
    max_value=24.0,
    value=3.0
)

attendance = st.number_input(
    "Enter your attendance percentage",
    min_value=0.0,
    max_value=100.0,
    value=80.0
)

# Prediction button
if st.button("Predict My Performance"):

    new_student = pd.DataFrame({
        "Study_Hours": [hours],
        "Attendance": [attendance]
    })

    prediction = model.predict(new_student)[0]

    st.success("Predicted Performance: " + prediction)

    if prediction == "Excellent":
        st.write("🌟 Great! Keep maintaining your study routine.")

    elif prediction == "Average":
        st.write("📖 Try increasing your study time and revising regularly.")

    else:
        st.write("💡 Follow a regular study timetable and improve attendance.")

st.divider()

st.caption("Smart Study Pattern Analyzer | AI & DS Student Project")
