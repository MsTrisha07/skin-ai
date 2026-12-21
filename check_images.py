import os
import pandas as pd
from PIL import Image

img_dir = "data/images"
files = set(os.listdir(img_dir))
print("files in folder:", len(files))

for name in ["train", "val", "test"]:
    df = pd.read_csv(f"splits/{name}.csv")
    missing = [i for i in df["image_id"] if i + ".jpg" not in files]
    print(name, len(df), "missing:", len(missing))

df = pd.read_csv("splits/train.csv")
img = Image.open(f"{img_dir}/{df['image_id'].iloc[0]}.jpg")
print(img.size, img.mode)
