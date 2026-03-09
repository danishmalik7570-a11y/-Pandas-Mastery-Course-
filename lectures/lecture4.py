# Developer: Muhammad Danish
# Lecture 4: Statistical Operations & Custom Functions
import pandas as pd

data = {
    'student' : ['ali','hassan','ahmed'],
    'Math' : [90,80,70],
    'English' : [85,75,65],
    'Science' : [75,65,55]
}

data = pd.DataFrame(data)
print(data)

# print(data['Math'].sum())
# print(data['Math'].mean())
# print(data['Math'].max())
# print(data['Math'].min())   

# data ['Total'] = data['Math'] + data['English'] + data['Science']
# print(data)

# data ['Average'] = data['Total'] / 3
# print(data)

# data = data.drop('Total', axis=1)
# print(data)

def grade(m):
    if m >= 90:
        return 'A'
    elif m >= 80:
        return 'B'
    elif m >= 70:
        return 'C'
    elif m >= 60:
        return 'D'
    else:
        return 'F'
    data['Math_grade'] = data['Math'].apply(grade)
    print(data)