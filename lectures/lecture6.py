# Developer: Muhammad Danish
# Lecture 6: Handling Missing Data (NULL Values)
import pandas as pd
import numpy as np

data = {
       ' stundets':['ali','hassan','ahmed'],
       'Math':[90,np.nan,70],
       'English':[np.nan,75,65],
       'Science':[75,65,np.nan]

}
data = pd.DataFrame(data)
print(data)


# Detecting Missing Values

print(data.isnull())


print(data.isnull().sum())


# Dropping Missing Values

print(data.dropna())


# filling miising vaalues

data_fill = data.fillna(0)
print(data_fill)