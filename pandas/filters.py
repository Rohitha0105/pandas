import pandas as pd
print("Enter 4 random numbers by space seperated: ")
num = input().strip().split()
num = [float(nums) for nums in num]
try:
    if len(num) != 4:
        raise ValueError ("Please Provide exactly 4 numbers: ")
    total_data = pd.Series(num)
    print(total_data)
    filtered = total_data[total_data>10]
    print("Values > 10: ")
    print(filtered)
except ValueError as e:
    print(f"Error:{e}")
