
print("SMART STUDY PATTERN ANALYZER")

# Get student details
name = input("Enter student name: ")

hours = float(input("Enter daily study hours: "))

attendance = float(input("Enter attendance percentage: "))

marks = int(input("Enter your marks: "))

# Display student details
print("\n----- STUDENT REPORT -----")

print("Name:", name)
print("Study Hours:", hours)
print("Attendance:", attendance, "%")
print("Marks:", marks)

# Analyse performance
if marks >= 80:
    print("Performance: Excellent")

elif marks >= 50:
    print("Performance: Average")

else:
    print("Performance: Needs Improvement")

# Study suggestion
if hours < 2:
    print("Suggestion: Increase your study hours.")

else:
    print("Suggestion: Keep maintaining your study routine.")



import pandas as pd

# Read student dataset
data = pd.read_csv("students.csv")

# Display student information
print("STUDENT DATASET")

print(data)

# 1. Calculate average marks
average = data["Marks"].mean()
print("Average Marks:", average)

# 2. Calculate average study hours
avg_hours = data["Study_Hours"].mean()
print("Average Study Hours:", avg_hours)

# 3. Find highest marks
highest = data["Marks"].max()
print("Highest Marks:", highest)

# 4. Find top student
top_student = data.loc[data["Marks"].idxmax()]
print("Top Student:", top_student["Name"])

# 5. Find students needing improvement
low_students = data[data["Marks"] < 50]

print("Students Needing Improvement:")
print(low_students)
