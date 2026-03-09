# Developer: Muhammad Danish
# Lecture 5: Sorting & Ranking Data
import pandas as pd


data = {
    'student' : ['ali','hassan','ahmed'],
    'Math' : [90,80,70],
    'English' : [85,75,65],
    'Science' : [75,65,55]
}

data = pd.DataFrame(data)
print(data)

print(data.sort_values(by='Math', ascending=False))
print(data.sort_values(by='English', ascending=False))
print(data.sort_values(by='Science', ascending=False))