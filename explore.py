import pandas as pd
df = pd.read_csv("data/HAM10000_metadata.csv")
print(df.head())
print(df["dx"].value_counts())
import matplotlib.pyplot as plt

print("images:", len(df))
print("unique lesions:", df["lesion_id"].nunique())
print(df.isna().sum())

df["dx"].value_counts().plot(kind="bar")
plt.title("HAM10000 class counts")
plt.show()
