# Developer: Muhammad Danish
# Lecture 1: Introduction to Pandas Data Structures
import pandas as pd

# Data Structures in Pandas

# Pandas ke main 2 data structures hain:

# Series – Ek dimensional labeled array (jaise ek column).

# DataFrame – Two-dimensional table (rows aur columns) – jaise Excel sheet.

# data = pd.Series([1,2,3,4,5])
# print(data)

data ={
    'name': ['John', 'Anna', 'Peter', 'Linda'],
    'age': [28, 22, 34, 42],
    'city': ['New York', 'Paris', 'Berlin', 'London'],
    'salary': [50000, 62000, 54000, 46000],
    'married': [True, False, True, False],
    'children': [2, 0, 3, 0],
    
}
data = pd.DataFrame(data)
# print(data)

print(data.shape)
print(data.columns)
print(data.dtypes)

ages=data[['age','city']]
print(ages)

print(data.head())


print(data.tail())
