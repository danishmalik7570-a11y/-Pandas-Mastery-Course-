# Developer: Muhammad Danish
# Lecture 7: Grouping & Aggregation
import pandas as pd

# GroupBy kya hota hai?

# groupby() ka use tab hota hai jab:

# Hume data ko kisi category ke hisaab se divide karna ho

# Phir har group par calculations (sum, mean, count) karni hon


import pandas as pd

data ={
    'Student': ['Ali', 'Sara', 'John', 'Ayesha', 'Zara', 'Ali', 'Sara'],
    'Class': ['10th', '10th', '9th', '10th', '9th', '9th', '9th'],
    'Math': [85, 92, 78, 90, 88, 80, 95],
    'English': [80, 95, 70, 85, 90, 75, 88]
}

data = pd.DataFrame(data)
print(data)

# class_avg=data.groupby('Class').mean(numeric_only=True)
# print(class_avg)

# math_avg=data.groupby('Class').mean(numeric_only=True)['Math']
# print(math_avg)   

# Multiple Aggregations (sum, mean, count)

# agg_data=data.groupby('Class').agg({'Math':['mean','sum','count'],'English':['mean','sum','count']})
# print(agg_data)


data.groupby('Class')['Student'].count()
print(data)

group_multi = df.groupby(['Class', 'Student']).mean()
print(group_multi)
