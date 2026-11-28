import pandas as pd

df = pd.read_csv('data/Messy_Employee_dataset.csv')
df.index = df['Employee_ID']
print(df.info())