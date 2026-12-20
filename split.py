import pandas as pd
import numpy as np

df = pd.read_csv("data/HAM10000_metadata.csv")

print("images:", len(df))
print("unique lesions:", df["lesion_id"].nunique())
print(df.isna().sum())

# shuffle the LESIONS (not images), then cut into 70/15/15
rng = np.random.default_rng(42)
lesions = df["lesion_id"].unique()
rng.shuffle(lesions)

n = len(lesions)
n_test = int(0.15 * n)
n_val = int(0.15 * n)

test_ids = set(lesions[:n_test])
val_ids = set(lesions[n_test:n_test + n_val])
train_ids = set(lesions[n_test + n_val:])

train = df[df["lesion_id"].isin(train_ids)]
val = df[df["lesion_id"].isin(val_ids)]
test = df[df["lesion_id"].isin(test_ids)]

print(len(train), len(val), len(test))
print("overlap train/test:", len(train_ids & test_ids))
print("overlap train/val:", len(train_ids & val_ids))
print(test["dx"].value_counts())
import os
os.makedirs("splits", exist_ok=True)
train.to_csv("splits/train.csv", index=False)
val.to_csv("splits/val.csv", index=False)
test.to_csv("splits/test.csv", index=False)
