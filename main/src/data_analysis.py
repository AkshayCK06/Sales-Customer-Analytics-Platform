
import pandas as pd 
import data_generation

df_cust = pd.DataFrame(data_generation.generate_customer_data())

# Inspecting the dataset
df_cust.head(10)
df_cust.info()
df_cust.describe()

# saving the dataset to a CSV file
df_cust.to_csv('customer_data.csv', index=False)





