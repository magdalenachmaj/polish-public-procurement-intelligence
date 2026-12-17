import pandas as pd

input_file = "data/processed/notices_contract_2025_01.csv"

output_file = "data/processed/notices_contract_2025_01_clean.csv"

df = pd.read_csv(input_file)

# Convert publication date to datetime
df["publicationDate"] = pd.to_datetime(
    df["publicationDate"],
    utc=True
)

# Keep only January 2025
january_df = df[
    (df["publicationDate"] >= "2025-01-01T00:00:00Z") &
    (df["publicationDate"] < "2025-02-01T00:00:00Z")
].copy()

# Quality checks
print("ORIGINAL RECORDS:", len(df))
print("JANUARY RECORDS:", len(january_df))
print("REMOVED RECORDS:", len(df) - len(january_df))
print("DUPLICATES:", january_df["objectId"].duplicated().sum())

# Save clean dataset
january_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("\nCLEAN DATASET SAVED:", output_file)
