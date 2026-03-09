# Merging, Joining & Concatenation


# Real life me data aksar alag-alag files / tables me hota hai.
# 👉 Pandas humein ye data combine karne ki power deta hai.

# merge() – SQL JOIN jaisa
# 🔸 Kab use hota hai?

# Jab common column (key) ho

# Jaise: Student_ID, Emp_ID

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