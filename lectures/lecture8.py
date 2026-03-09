# Developer: Muhammad Danish
# Lecture 8: Merging, Joining & Concatenation
import pandas as pd


students= pd.DataFrame({
    'Student_ID': [1,2,3,4,5],
    'Student_Name': ['John', 'Anna', 'Peter', 'Linda', 'Mark'],
    'Student_Age': [28, 22, 34, 42, 29]
})

print(students)

marks = pd.DataFrame({
    'Student_ID': [1,2,3,4,5],
    'Student_Marks': [85, 92, 78, 90, 88]
})

print(marks)