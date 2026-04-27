import pandas as pd
df = pd.read_csv('survay.csv')
print(df)

print(df.head(3))
print(df.tail(3))
print(df.shape)
print(df.info())
print(df.describe())
print(df.isnull().sum())
