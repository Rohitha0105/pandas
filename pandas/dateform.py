import pandas as pd
try:
    df = pd.read_csv('hospital_data.csv')
    series = df['Admission_Date']
    print("\n Original Admission_Date series")
    print(series)
    print("\n Convert Admission_Date series")
    confirm = input().strip().lower()
    if confirm == 'yes':
        data_series = pd.to_datetime(series,format='%Y-%m-%d')
        f_series = data_series.dt.strftime('%d-%m-%Y')
        print("\n Admission date series  after converstion to DD-MM-YYYY")
        print(f_series)
    """ data_series = pd.to_datetime(series,format='%Y-%m-%d')
    print("\n Admission Date series after converting to datetime:")
    print(data_series) """
    df['Admission_Date'] = data_series
    df.to_csv('hospital_data.csv',index=False)
    print("\n Updated CSV saved to 'hospital_data.csv'")
except FileNotFoundError:
    print("Error: 'Hospital_data.csv' not found.")