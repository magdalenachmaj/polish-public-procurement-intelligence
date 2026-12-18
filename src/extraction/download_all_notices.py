import requests
import pandas as pd
import os
import argparse
from datetime import date
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# API address
url = "https://ezamowienia.gov.pl/mo-board/api/v1/notice"

headers = {
    "User-Agent": "PolishPublicProcurementIntelligence/1.0",
    "Accept": "application/json"
}

# Command-line arguments
parser = argparse.ArgumentParser(
    description="Download public procurement notices from BZP API."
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

# Search parameters
params = {
    "NoticeType": args.notice_type,
    "PublicationDateFrom": f"{args.date_from}T00:00:00",
    "PublicationDateTo": f"{args.date_to}T23:59:59",
    "PageSize": 500
}

# Columns to save
columns = [
    "objectId",
    "tenderId",
    "noticeType",
    "noticeNumber",
    "bzpNumber",
    "publicationDate",
    "orderObject",
    "cpvCode",
    "submittingOffersDate",
    "procedureResult",
    "organizationName",
    "organizationCity",
    "organizationProvince",
    "organizationCountry",
    "organizationNationalId",
    "organizationId",
    "clientType",
    "orderType",
    "tenderType",
    "isTenderAmountBelowEU"
]

all_notices = []
seen_ids = set()
page_number = 1

retry_strategy = Retry(
    total=5,
    backoff_factor=2,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"],
    respect_retry_after_header=True
)

adapter = HTTPAdapter(max_retries=retry_strategy)

try:
    with requests.Session() as session:
        session.mount("https://", adapter)
        session.mount("http://", adapter)

        while True:
            print(f"\nDownloading page: {page_number}")

            response = session.get(
                url,
                headers=headers,
                params=params,
                timeout=60
            )

            print("HTTP STATUS:", response.status_code)

            response.raise_for_status()

            data = response.json()

            if not isinstance(data, list):
                raise ValueError("Unexpected API response format.")

            if not data:
                print("No more records.")
                break

            for notice in data:
                object_id = notice.get("objectId")

                if not object_id:
                    raise ValueError("Record without objectId.")

                if object_id in seen_ids:
                    raise ValueError(
                        f"Duplicate objectId detected: {object_id}"
                    )

                seen_ids.add(object_id)

                record = {
                    column: notice.get(column)
                    for column in columns
                }

                all_notices.append(record)

            print("Records on this page:", len(data))
            print("Total downloaded:", len(all_notices))

            # Prepare next page
            params["SearchAfter"] = data[-1]["objectId"]
            page_number += 1

            if len(data) < params["PageSize"]:
                break

    # Create DataFrame
    df = pd.DataFrame(all_notices, columns=columns)

    # Save CSV
    output_folder = "data/processed"
    os.makedirs(output_folder, exist_ok=True)

    output_file = os.path.join(
    output_folder,
    f"notices_{args.notice_type}_{args.date_from}_{args.date_to}.csv"
)

    df.to_csv(
        output_file,
        index=False,
        encoding="utf-8-sig"
    )

    print("\n--- DOWNLOAD SUMMARY ---")
    print("Total records:", len(df))
    print("Unique objectIds:", df["objectId"].nunique())
    print("CSV saved to:", output_file)

except requests.exceptions.RequestException as error:
    print("\nAPI ERROR:", error)

except (ValueError, KeyError) as error:
    print("\nDATA ERROR:", error)
