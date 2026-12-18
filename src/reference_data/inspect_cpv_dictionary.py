from pathlib import Path
import pandas as pd

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# CPV dictionary file
INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "cpv_dictionary.xlsx"

# Read Excel file
excel_file = pd.ExcelFile(INPUT_FILE)

print("Available sheets:")
print(excel_file.sheet_names)

# Read the first sheet
df = pd.read_excel(INPUT_FILE, sheet_name=0)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 10 rows:")
print(df.head(10).to_string())

print("\nDataset shape:")
print(df.shape)


# Check missing values
print("\nMissing values:")
print(df[["CODE", "PL"]].isna().sum())

# Check duplicate CPV codes
print("\nDuplicate CPV codes:")
print(df["CODE"].duplicated().sum())

# Check unique CPV codes
print("\nUnique CPV codes:")
print(df["CODE"].nunique())


# Prepare Polish CPV dictionary
cpv_dictionary = df[["CODE", "PL"]].copy()

# Rename columns
cpv_dictionary.columns = ["cpv_code", "cpv_description"]

# Save as CSV
OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "cpv_dictionary_pl.csv"

cpv_dictionary.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print(f"\nPolish CPV dictionary saved to: {OUTPUT_FILE}")
print(f"Number of records: {len(cpv_dictionary)}")