import pandas as pd
try:
    df = pd.read_csv('hospital_data.csv')
    print("\n Original hospital Data Frame")
    print(df)
    print("\n Missing Values: ")
    print(df.isna())
    df_filled = df.copy()
    df_filled['Name'] = df_filled['Name'].fillna('Unknown')
    df_filled['Age'] = df_filled['Age'].fillna(df_filled['Age'].mean())
    df_filled['Bill'] = df_filled['Bill'].fillna(0)
    print("\n dataframe after filling by default: ")
    print(df_filled)
except FileNotFoundError:
    print("Error: 'hospital_data.csv' not found")