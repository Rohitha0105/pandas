import pandas as pd 
print("Enter 4 numbers, space seperated: ")
nums = input().strip().split()
try:
    if len(nums) != 4:
        raise ValueError("Please enter 4 numbers only!!!")
    series = pd.Series(nums,index=['a','b','c','d'])
    print("\n Original series: ")
    print(series) 
    doubled = series*2
    print("\n series after doubling series: ")
    print(doubled)
    added = series+100
    print("\n series after adding 100: ")
    print(added)
except ValueError as e:
    print(f"Error:{e}")