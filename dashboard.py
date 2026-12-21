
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


# Smart Study Habit Score

st.divider()

st.subheader("🎯 Smart Study Habit Score")

if st.button("Calculate My Study Score"):

    study_score = min((hours / 6) * 50, 50)
    attendance_score = (attendance / 100) * 50

    total_score = round(study_score + attendance_score)

    st.metric("Your Study Habit Score", str(total_score) + " / 100")

    if total_score >= 80:
        st.success("Excellent study habits! Keep it up.")

    elif total_score >= 50:
        st.info("Good progress! Try to improve your routine.")

    else:
        st.warning("You need a better study schedule.")

    st.progress(total_score / 100)


# Personalized Study Recommendations

st.divider()

st.subheader("📚 Personalized Study Recommendations")

if st.button("Generate My Study Plan"):

    st.write("### Your Recommendations")

    if hours < 3:
        st.warning("Increase your daily study time to at least 3 hours.")
    else:
        st.success("Your study time is good. Keep practising.")

    if attendance < 75:
        st.warning("Improve your attendance to at least 75%.")
    else:
        st.success("Your attendance is good.")

    st.write("### Suggested Daily Routine")

    st.write("🌅 Morning: Revise previous topics - 1 hour")
    st.write("📖 Afternoon: Learn new topics - 1 hour")
    st.write("🌙 Evening: Practise questions - 1 hour")

    st.info("Take short breaks between study sessions!")

st.caption("Smart Study Pattern Analyzer | AI & DS Student Project")
