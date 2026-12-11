
import pandas as pd 
import data_generation

df_cust = pd.DataFrame(data_generation.generate_customer_data())

# Inspecting the dataset
#df_cust.head(10)
#df_cust.info()
#df_cust.describe()

print(df_cust["city"].value_counts())
print(df_cust["age"].describe())
print(df_cust["customer_segment"].value_counts())
#Check for duplicates and missing values
print(df_cust.duplicated().sum())
print(df_cust.isnull().sum())
# saving the dataset to a CSV file
df_cust.to_csv('customer_data.csv', index=False)





