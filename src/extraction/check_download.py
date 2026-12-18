import pandas as pd

file_path = "data/processed/notices_ContractNotice_2025-01-01_2025-01-31.csv"

df = pd.read_csv(file_path)

print("CSV ROWS:", len(df))
print("UNIQUE OBJECT IDs:", df["objectId"].nunique())
print("DUPLICATE OBJECT IDs:", df["objectId"].duplicated().sum())
print("MISSING OBJECT IDs:", df["objectId"].isna().sum())

print("\nNOTICE TYPES:")
print(df["noticeType"].value_counts(dropna=False))

print("\nPUBLICATION DATE RANGE:")
print(df["publicationDate"].min())
print(df["publicationDate"].max())



# Check records outside January 2025

df["publicationDate"] = pd.to_datetime(
    df["publicationDate"],
    utc=True
)

outside_january = df[
    (df["publicationDate"] < "2025-01-01T00:00:00Z") |
    (df["publicationDate"] >= "2025-02-01T00:00:00Z")
]

print("\nRECORDS OUTSIDE JANUARY:", len(outside_january))

print("\nFIRST 10 RECORDS OUTSIDE JANUARY:")

print(
    outside_january[
        ["objectId", "noticeNumber", "publicationDate"]
    ].head(10).to_string(index=False)
)

print("\nRECORDS PUBLISHED ON FEBRUARY 1:")

february_records = df[
    df["publicationDate"].dt.date.astype(str) == "2025-02-01"
]

print(len(february_records))

