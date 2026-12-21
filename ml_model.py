
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Read student dataset
data = pd.read_csv("students.csv")

# Create performance categories using marks
def get_performance(marks):
    if marks >= 80:
        return "Excellent"
    elif marks >= 50:
        return "Average"
    else:
        return "Needs Improvement"

data["Performance"] = data["Marks"].apply(get_performance)

# Select input data
X = data[["Study_Hours", "Attendance"]]

# Select output data
y = data["Performance"]

# Create machine learning model
model = DecisionTreeClassifier(max_depth=3, random_state=42)

# Train the model
model.fit(X, y)

print("Machine Learning Model Trained Successfully!")

# Get new student details
hours = float(input("Enter study hours: "))
attendance = float(input("Enter attendance percentage: "))

# Predict performance
new_student = pd.DataFrame({
    "Study_Hours": [hours],
    "Attendance": [attendance]
})

prediction = model.predict(new_student)

print("Predicted Performance:", prediction[0])
