import requests
import pandas as pd
import os

# API address
url = "https://ezamowienia.gov.pl/mo-board/api/v1/notice"

headers = {
    "User-Agent": "PolishPublicProcurementIntelligence/1.0",
    "Accept": "application/json"
}

# Search parameters
params = {
    "NoticeType": "ContractNotice",
    "PublicationDateFrom": "2025-01-01T00:00:00",
    "PublicationDateTo": "2025-01-31T23:59:59",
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

try:
    with requests.Session() as session:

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
        "notices_contract_2025_01.csv"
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
