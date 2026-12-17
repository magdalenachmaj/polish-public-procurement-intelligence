import requests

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
    # 1. Send request to BZP API
    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=30
    )

    # 2. Display response information
    print("HTTP STATUS:", response.status_code)
    print("FINAL URL:", response.url)
    print("CONTENT TYPE:", response.headers.get("Content-Type"))

    # 3. Check HTTP response
    response.raise_for_status()

    # 4. Convert response to JSON
    data = response.json()

    print("\nJSON PARSED SUCCESSFULLY!")
    print("DATA TYPE:", type(data))

    # 5. Display structure of returned data
    if isinstance(data, dict):

        print("\nAVAILABLE KEYS:")
        print(list(data.keys()))

    elif isinstance(data, list):

        print("\nNUMBER OF RECORDS:", len(data))

        if len(data) > 0:

            first_record = data[0]

            print("\nFIRST RECORD TYPE:")
            print(type(first_record))

            if isinstance(first_record, dict):

                print("\nFIELD NAMES:")
                print(list(first_record.keys()))

                print("\nFIELD NAMES AND DATA TYPES:")

                for key, value in first_record.items():
                    print(f"{key}: {type(value).__name__}")
                    print("\nHTML BODY PREVIEW:")
                    print(first_record["htmlBody"][:2000])

            else:
                print("\nFIRST RECORD IS NOT A DICTIONARY.")
                print("RECORD VALUE TYPE:", type(first_record))

    else:
        print("\nUNEXPECTED DATA FORMAT:")
        print(type(data))

except requests.exceptions.RequestException as error:

    print("\nCONNECTION ERROR:")
    print(error)

except ValueError as error:

    print("\nJSON PARSING ERROR:")
    print(error)
