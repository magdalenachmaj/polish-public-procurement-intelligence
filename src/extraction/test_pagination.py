import requests

url = "https://ezamowienia.gov.pl/mo-board/api/v1/notice"

headers = {
    "User-Agent": "PolishPublicProcurementIntelligence/1.0",
    "Accept": "application/json"
}

base_params = {
    "NoticeType": "ContractNotice",
    "PublicationDateFrom": "2025-01-01T00:00:00",
    "PublicationDateTo": "2025-01-31T23:59:59",
    "PageSize": 5
}

try:
    # PIERWSZA STRONA
    print("\n--- FIRST PAGE ---")

    response = requests.get(
        url,
        headers=headers,
        params=base_params,
        timeout=30
    )

    response.raise_for_status()
    first_page = response.json()

    print("NUMBER OF RECORDS:", len(first_page))

    for notice in first_page:
        print(
            notice.get("objectId"),
            notice.get("noticeNumber")
        )

    if not first_page:
        print("No records found.")
    else:
        # Pobieramy objectId ostatniego rekordu
        last_object_id = first_page[-1]["objectId"]

        # DRUGA STRONA
        print("\n--- SECOND PAGE ---")

        second_params = base_params.copy()
        second_params["SearchAfter"] = last_object_id

        response = requests.get(
            url,
            headers=headers,
            params=second_params,
            timeout=30
        )

        response.raise_for_status()
        second_page = response.json()

        print("NUMBER OF RECORDS:", len(second_page))

        for notice in second_page:
            print(
                notice.get("objectId"),
                notice.get("noticeNumber")
            )

except requests.exceptions.RequestException as error:
    print("API ERROR:", error)

except (KeyError, IndexError) as error:
    print("DATA ERROR:", error)
