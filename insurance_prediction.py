import pandas as pd 
df = pd.read_csv("insurance.csv")

print(df.head())
print(df.shape)
df.info()