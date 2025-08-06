import pandas as pd
print("Enter 5 random numbers, space seperated: ")
nums = input().strip().split()
nums = [float(num) for num in nums]
try:
    if len(nums) != 5:
        raise ValueError("Please enter 5 numbers only!!!")
    series = pd.Series(nums,index=['a','b','c','d','e'])
    print("\n Original series: ")
    print(series)
    print("\n Statstics: ")
    print(f"Mean:{series.mean()}")
    print(f"Sum:{series.sum()}")
    print(f"Max:{series.max()}")
    print(f"Min:{series.min()}")
    print("\n Attributes")
    print(f"Index:{series.index.tolist()}")
    print(f"Values:{series.values.tolist()}")
    print(f"DataType: {series.dtype}")
except ValueError as e:
    print(f"Error:{e}")