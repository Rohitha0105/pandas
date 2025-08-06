import pandas as pd 
data = {'Name': ['Mark','steve','Jeeny'],
        'Age':[22,21,22],
        'Branch':['EEE','CSE','Mech']}
dframe = pd.DataFrame(data)
print(dframe)
print(dframe['Name'])
print(dframe[['Name','Branch']])
print(dframe.iloc[2])
Stipend=[10000,11000,9000]
print(dframe)
dframe.insert(1,'Salary',Stipend)
print(dframe)
dframe.at[2,'Age'] = 25
print(dframe)