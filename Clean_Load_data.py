import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sqlalchemy import create_engine

df = pd.read_csv('customer_shopping_behavior.csv')

# MySQL connection
username = "root"
password = "Mysql#123!!!"
host = "localhost"
port = "3306"
database = "customer_behavior"

print(df.head())
print(df.info())
print(df.describe(include='all'))
# print(df.isnull().sum())

df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))

print(df.isnull().sum())

df.columns = df.columns.str.strip()
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ", "_")
df = df.rename(columns = {'purchase_amount_(usd)' : 'purchase_amount'})

print(df.columns)

# creating a column age_group
labels = ['Yound Adult', 'Adult', 'Middle Age', 'Senior']
df['age_group'] = pd.qcut(df['age'], q=4, labels = labels)

print(df[['age','age_group']].head(10))

engine = create_engine(
    f"mysql+mysqlconnector://{username}:{password}@{host}:{port}/{database}"
)

# purschase column purchase_frequency_days
frequency_mapping = {
    'Fortnightly': 14,
    'Weekly': 7,
    'Monthly': 30,
    'Quarterly': 90,
    'Bi-weekly': 14,
    'Annually': 365,
    'Every 3 months': 90
}
df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping).astype('Int64')

print(df[['purchase_frequency_days', 'frequency_of_purchases']].head(10))

print(df[['discount_applied', 'promo_code_used']].head(10))
print((df['discount_applied'] == df['promo_code_used']).all()) #true so removing one column
df =  df.drop('promo_code_used', axis = 1)
print(df.columns)

# Write DataFrame to MySQL
table_name = "customer"

df.to_sql("customer", engine, if_exists="replace", index=False)

print("Data successfully loaded into MySQL!")

# Read sample
result = pd.read_sql("SELECT * FROM customer LIMIT 5;", engine)
print(result)
print(df.columns)
