import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("customer_shopping_behavior.csv")

# print(df.describe(include="all"))
# print(df.isnull().sum())

# Replacing Missing Values With Median According to their category

df["Review Rating"] = df.groupby("Category")["Review Rating"].transform(lambda x: x.fillna(x.median()))


# Changing Column names into snack-case so that it will be easy to refer their names in python and sql code

df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ","_")
df = df.rename(columns={"purchase_amount_(usd)":"purchase_amount"})

# creating a new column age_group to categorize customers into different age groups

labels = ["Young Adult", "Adult", "Middle-aged", "Senior"]
df["age_group"] = pd.qcut(df["age"], q=4, labels=labels) 

# creating a new column purchase_frequency_days(numeric) 

frequency_mapping = {
"Fortnightly" : 14,
"Weekly" : 7,
"Monthly" : 30,
"Annually" : 365,
"Quarterly" : 90,
"Bi-Weekly" : 14,
"Every 3 Months" : 90
}

df["purchase_frequency_days"] = df["frequency_of_purchases"].map(frequency_mapping)

df.drop("promo_code_used", axis= 1, inplace = True)

#connecting to MySQL database and creating a table with the data from the dataframe

username = "root"
password = "<YOUR_MYSQL_PASSWORD>"
host = "localhost"
port = "3306"
database = "customer_behaviour"

engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}")

table_name = "mytable"
df.to_sql(table_name, engine, if_exists="replace", index=False)