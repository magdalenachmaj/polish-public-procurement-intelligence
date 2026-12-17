import requests
import json

url = "https://ezamowienia.gov.pl/mo-board/api/v1/notice/stats"

headers = {
    "User-Agent": "PolishPublicProcurementIntelligence/1.0",
    "Accept": "application/json"
}

params = {
    "PublicationDateFrom": "2025-01-01T00:00:00",
    "PublicationDateTo": "2025-01-31T23:59:59"
}

try:
    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=30
    )

    print("HTTP STATUS:", response.status_code)

    response.raise_for_status()

    data = response.json()

    print("\nAPI RESPONSE:")
    print(json.dumps(data, indent=4, ensure_ascii=False))

except requests.exceptions.RequestException as error:
    print("API ERROR:", error)

except ValueError as error:
    print("JSON ERROR:", error)
