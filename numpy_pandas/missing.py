import pandas as pd
import numpy as np
series = pd.Series([10,np.nan,30,np.nan,50],index=['a','e','i','o','u'])
print(series)
print("/n missing vlaues: ")
print(series.isna())
filled_series = series.fillna(0)
print("\n series after filling NaN with 0: ")
print(filled_series)
dropped_series = series.dropna()
print("/n series after dropping missing values: ")
print(dropped_series)