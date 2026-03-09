# Developer: Muhammad Danish
# Lecture 2: Basic DataFrame Operations & Filtering
import pandas as pd

data ={
    'name': ['John', 'Anna', 'Peter', 'Linda'],
    'age': [28, 22, 34, 42],
    'city': ['New York', 'Paris', 'Berlin', 'London'],
    'salary': [50000, 62000, 54000, 46000],
    'married': [True, False, True, False],
    'children': [2, 0, 3, 0],
}

data = pd.DataFrame(data)
print(data)

print(data.iloc[0:2])


high_salary = data[data['salary'] > 50000]
print(high_salary)

avg_salary = data['salary'].mean()
print(avg_salary)

high_salary = data[data['salary'] > avg_salary]
print(high_salary)

data["total_salary"] = data["salary"] + data["children"]
print(data)

data.drop("total_salary", axis=1, inplace=True)
print(data)
