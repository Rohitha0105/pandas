import pandas as pd
try:
    df = pd.read_csv('hospital_data.csv')
    print("\n Original Hospital DataFrame")
    print(df)
    df['Discount'] = df['Bill']*0.9
    sorted_df = df.sort_values('Bill',ascending=False)
    print("\n Sorted by Medical Bills (descending Order): ")
    print(sorted_df)
except FileNotFoundError:
    print("Error: 'Hospital_data.csv' not found.")