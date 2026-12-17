import requests
from bs4 import BeautifulSoup


def extract_text_from_html(html_content):

    if not html_content:
        return ""

    soup = BeautifulSoup(html_content, "html.parser")

    for element in soup(["style", "script", "head"]):
        element.decompose()

    return soup.get_text(separator="\n", strip=True)


url = "https://ezamowienia.gov.pl/mo-board/api/v1/notice"

headers = {
    "User-Agent": "PolishPublicProcurementIntelligence/1.0",
    "Accept": "application/json"
}

params = {
    "NoticeType": "ContractNotice",
    "PublicationDateFrom": "2025-01-01T00:00:00",
    "PublicationDateTo": "2025-01-31T23:59:59",
    "PageSize": 1
}


try:
    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    if not isinstance(data, list) or len(data) == 0:
        print("No notices found.")
    else:

        notice = data[0]

        html_content = notice.get("htmlBody", "")

        extracted_text = extract_text_from_html(html_content)

        print("\nNOTICE ID:")
        print(notice.get("objectId"))

        print("\nTENDER ID:")
        print(notice.get("tenderId"))

        print("\nEXTRACTED NOTICE TEXT:")
        print(extracted_text[:5000])

        print("\nTOTAL TEXT LENGTH:")
        print(len(extracted_text))

        from pathlib import Path

        output_folder = Path("data/processed")
        output_folder.mkdir(parents=True, exist_ok=True)

        output_file = output_folder / "sample_notice.txt"

        output_file.write_text(
            extracted_text,
            encoding="utf-8"
        )

        print("\nFILE SAVED:")
        print(output_file)


except requests.exceptions.RequestException as error:
    print("API CONNECTION ERROR:", error)

except ValueError as error:
    print("DATA PARSING ERROR:", error)
