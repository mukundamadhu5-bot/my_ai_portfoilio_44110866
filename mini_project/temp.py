
import os
import pandas as pd

file_path = "data/commits.csv"

print("Current folder:", os.getcwd())
print("CSV file exists:", os.path.exists(file_path))

if os.path.exists(file_path):

    print("File size:", os.path.getsize(file_path), "bytes")

    if os.path.getsize(file_path) == 0:
        print("ERROR: CSV file is empty!")

    else:
        try:
            df = pd.read_csv(file_path)

            print("\nDataset loaded successfully!")
            print("Rows:", len(df))
            print("Columns:", df.columns.tolist())
            print("\nFirst 5 rows:")
            print(df.head())

        except Exception as e:
            print("CSV ERROR:", e)

else:
    print("ERROR: commits.csv not found!")

