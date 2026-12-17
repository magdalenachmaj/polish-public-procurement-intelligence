
import requests
import csv
import re

from pathlib import Path
from bs4 import BeautifulSoup


url = "https://ezamowienia.gov.pl/mo-board/api/v1/notice"

headers = {
    "User-Agent": "PolishPublicProcurementIntelligence/1.0",
    "Accept": "application/json"
}

params = {
    "NoticeType": "ContractNotice",
    "PublicationDateFrom": "2025-01-01T00:00:00",
    "PublicationDateTo": "2025-01-31T23:59:59",
    "PageSize": 5
}


def extract_text_from_html(html_content):

    if not html_content:
        return ""

    soup = BeautifulSoup(html_content, "html.parser")

    for element in soup(["style", "script", "head"]):
        element.decompose()

    return soup.get_text(separator="\n", strip=True)



def get_value_after_label(lines, label):

    for i, line in enumerate(lines):

        if label.lower() in line.lower():

            for next_line in lines[i + 1:]:

                if next_line.strip():
                    return next_line.strip()

    return None


def extract_notice_fields(notice):

    html_content = notice.get("htmlBody", "")
    text = extract_text_from_html(html_content)

    lines = text.splitlines()

    # Numer ogłoszenia i data publikacji
    notice_number = None
    publication_date = None

    for line in lines:

        match = re.search(
            r"Ogłoszenie nr\s*(.*?)\s+z dnia\s+(\d{4}-\d{2}-\d{2})",
            line,
            flags=re.IGNORECASE
        )

        if match:
            notice_number = match.group(1).strip()
            publication_date = match.group(2)
            break

    # Pozostałe informacje
    title = get_value_after_label(
        lines,
        "2.3.) Nazwa zamówienia albo umowy ramowej:"
    )

    organization = get_value_after_label(
        lines,
        "1.2.) Nazwa zamawiającego:"
    )

    voivodeship = get_value_after_label(
        lines,
        "1.5.4.) Województwo:"
    )

    return {
        "object_id": notice.get("objectId"),
        "tender_id": notice.get("tenderId"),
        "notice_number": notice_number,
        "publication_date": publication_date,
        "title": title,
        "organization": organization,
        "voivodeship": voivodeship
    }


try:

    print("Connecting to BZP API...")

    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    notices = response.json()

    if not isinstance(notices, list):
        print("Unexpected API response format.")

    elif len(notices) == 0:
        print("No notices found.")

    else:

        print("Number of downloaded notices:", len(notices))

       

        extracted_notices = []

        for index, notice in enumerate(notices, start=1):

            notice_data = extract_notice_fields(notice)

            extracted_notices.append(notice_data)

            print(f"\nProcessed notice {index}")
            print("Notice number:", notice_data["notice_number"])
            print("Publication date:", notice_data["publication_date"])
            print("Organization:", notice_data["organization"])
            print("Voivodeship:", notice_data["voivodeship"])

        

        project_root = Path(__file__).resolve().parents[2]

        output_folder = project_root / "data" / "processed"
        output_folder.mkdir(parents=True, exist_ok=True)

        output_file = output_folder / "notices_5.csv"

        fieldnames = [
            "object_id",
            "tender_id",
            "notice_number",
            "publication_date",
            "title",
            "organization",
            "voivodeship"
        ]

        with open(
            output_file,
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()
            writer.writerows(extracted_notices)

        print("\n================================")
        print("PROCESSING COMPLETED")
        print("================================")

        print("Downloaded notices:", len(notices))
        print("Saved records:", len(extracted_notices))
        print("CSV file:", output_file)


except requests.exceptions.RequestException as error:

    print("API CONNECTION ERROR:", error)

except ValueError as error:

    print("DATA PARSING ERROR:", error)
