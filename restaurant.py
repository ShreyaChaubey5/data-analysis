import pandas as pd

df=pd.read_excel('Restaurant unclean data.xlsx')
print(df.isna().sum())
#print(df.head())
#print(df.isnull())

#remove duplicates
df['Restaurant Name']=df['Restaurant Name'].str.lower()
df['City']=df['City'].str.lower()
df['Cuisine']=df['Cuisine'].str.lower()
df.drop_duplicates(subset=['Restaurant Name', 'City', 'Cuisine'],inplace=True)
print("duplicates is removed")

df['Address']=df['Address'].fillna("abc street")
df['Date Opened']=df['Date Opened'].ffill()
df['Rating']=df['Rating'].clip(upper=5)

df.to_excel('cleaned_restaurant.xlsx')