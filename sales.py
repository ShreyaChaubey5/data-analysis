import pandas as pd

df=pd.read_excel('unclean_sales_data.xlsx')

#print some value of data o know how it look like
print(df.head())
#check if null value exist or not
print(df.isna().sum())
print(df.isnull())

#remove duplicates
df.drop_duplicates(inplace=True)

#handle null values
df['Product']=df['Product'].fillna(" Widget A")
df['Product']=df['Product'].replace("Super Widget","Widget D")
df['Quantity']=df['Quantity'].fillna(df['Quantity'].mean())
df['Quantity']=df['Quantity'].clip(lower=0)
df['Total']=df['Total'].fillna(df['Total'].median())
df['Total']=df['Total'].clip(lower=0)
df["Date"] = pd.to_datetime(df["Date"], errors="coerce", format="mixed")
df["Date"] = df["Date"].dt.strftime("%Y-%m-%d")

df.to_excel("clean_sales_data.xlsx",index=False)