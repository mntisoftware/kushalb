import numpy as np
import pandas as pd
df={
    'first score':[40,39,59,np.nan],
    'secand score':[np.nan,45,75,29],
    'third score':[60,50,65,79],
    'foreth score':[np.nan,45,np.nan,75]}
data=pd.DataFrame(df)
print(data)
print("\n To print first 4 lines:",data.head(3))
print("\n to display true for null values:",data.isnull())
print("\n to display fales for null values:",data.notnull())
print("\n imputing the missing value with another value:",data.fillna(30))
print(data.ffill())# fill with prives value
print(data.bfill())# fill with next value
print("\n to drop the column that contain missing value:",data.dropna())