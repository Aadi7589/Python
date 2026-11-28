import pandas as pd

df = pd.read_csv('data/Messy_Employee_dataset.csv')
df.index = df['Employee_ID']
def clean(df:pd.DataFrame):
    #Remove Duplicates
    df = df.drop_duplicates()
    
    # Change Date Type
    df['Join_Date'] = pd.to_datetime(df['Join_Date'])
    
    #Fill missing values
    df = df.fillna({'Age':0.0})
    
    #Standardize text
    df['First_Name'] = df['First_Name'].str.strip()
    df['Last_Name'] = df['Last_Name'].str.strip()
    df['First_Name'] = df['First_Name'].str.title()
    df['Last_Name'] = df['Last_Name'].str.title()
    return df
df = clean(df)

