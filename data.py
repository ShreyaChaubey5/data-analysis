import pandas as pd
import numpy as np

df=pd.read_excel('unclean_data.xlsx')
print(df.head(3))
print(df.info())
print(df.isna().sum())

#remove duplicates
df.drop_duplicates(inplace=True)
print("duplicates removed")

#fill missing values
df['Quantity']=df['Quantity'].fillna(df['Quantity'].mean())
df['Customer Email']=df['Customer Email'].fillna('abc@gmail.com')
df['Quantity']=df['Quantity'].clip(lower=0)
df['Order ID']=df['Order ID'].interpolate()
df['Date'] = pd.to_datetime(df['Date'])
df['Date'] = df['Date'].ffill()

df.to_excel('cleaned.xlsx',index=False)