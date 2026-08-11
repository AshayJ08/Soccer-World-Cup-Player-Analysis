import pandas as pd
import os

DATA_FOLDER = "data"

for file in os.listdir(DATA_FOLDER):
    if file.endswith(".csv"):
        path = os.path.join(DATA_FOLDER, file)

        df = pd.read_csv(path)

        print("\n" + "=" * 60)
        print(file)
        print("=" * 60)

        print("Rows:", df.shape[0])
        print("Columns:", df.shape[1])

        print("\nColumns:")
        print(df.columns.tolist())