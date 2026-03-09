# Developer: Muhammad Danish
# Lecture 3: Data Selection & Filtering (loc vs iloc)
import pandas as pd


data = {
    'students' : ['ali','hassan','ahmed'],
    'Math' : [90,80,70],
    'English' : [85,75,65],
    'Science' : [75,65,55]
}

data = pd.DataFrame(data)
print(data)

math_score = data['Math']
print(math_score)

subset = data[['students','Math']]
print(subset)

print(data.iloc[0])
print(data.iloc[1])
print(data.iloc[2])

print(data.loc[0])
print(data.loc[1])
print(data.loc[2])

high_math = data[data['Math'] > 80]
print(high_math)

filtered_data = data[(data['Math'] > 80) & (data['English'] > 80)]
print(filtered_data)

