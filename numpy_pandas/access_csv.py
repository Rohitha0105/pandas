import pandas as pd
import numpy as np
data = {
    'Patient_ID':['P001','P002','P003','P004','P005','P006'],
    'Name':['Vijay','Amith','Kiran','Ajay','Suresh',None],
    'Age':[34,30,None,60,25,50],
    'Department':['Carona','Cancer','Neurology','Cardiology','Cancer','Fever'],
    'Addmission_date':['2025-01-15','2025-01-15','2025-01-15','2025-01-15','2025-01-15','2025-01-15'],
    'Bill':[7000.80,76000.00,10000.00,20000.00,80000,None]
}
df = pd.DataFrame(data)
df.to_csv('hospital_data.csv',index=False)
print("Created data successfully")