import pandas as pd
import argparse
import os
from datetime import date, timedelta

# Command-line arguments
parser = argparse.ArgumentParser(
    description="Prepare a clean BZP notices dataset."
)

parser.add_argument(
    "--date-from",
    required=True,
    help="Start date, for example 2025-01-01"
)

parser.add_argument(
    "--date-to",
    required=True,
    help="End date, for example 2025-01-31"
)

parser.add_argument(
    "--notice-type",
    default="ContractNotice",
    help="Notice type (default: ContractNotice)"
)

args = parser.parse_args()

# Validate date range
try:
    start_date = date.fromisoformat(args.date_from)
    end_date = date.fromisoformat(args.date_to)
except ValueError:
    parser.error("Dates must use YYYY-MM-DD format.")

if start_date > end_date:
    parser.error("Start date cannot be later than end date.")

# Define date boundaries
end_date_exclusive = end_date + timedelta(days=1)

# Define input and output files
output_folder = "data/processed"

input_file = os.path.join(
    output_folder,
    f"notices_{args.notice_type}_{args.date_from}_{args.date_to}.csv"
)

output_file = os.path.join(
    output_folder,
    f"notices_{args.notice_type}_{args.date_from}_{args.date_to}_clean.csv"
)

df = pd.read_csv(input_file)

# Convert publication date to datetime
df["publicationDate"] = pd.to_datetime(
    df["publicationDate"],
    utc=True
)

# Keep only records within the selected date range
start_timestamp = pd.Timestamp(start_date, tz="UTC")
end_timestamp = pd.Timestamp(end_date_exclusive, tz="UTC")

clean_df = df[
    (df["publicationDate"] >= start_timestamp) &
    (df["publicationDate"] < end_timestamp)
].copy()

# Quality checks
print("ORIGINAL RECORDS:", len(df))
print("FILTERED RECORDS:", len(clean_df))
print("REMOVED RECORDS:", len(df) - len(clean_df))
print("DUPLICATES:", clean_df["objectId"].duplicated().sum())

# Save clean dataset
clean_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("\nCLEAN DATASET SAVED:", output_file)
