from pathlib import Path
import re
import csv

project_root = Path(__file__).resolve().parents[2]

input_file = (
    project_root
    / "data"
    / "processed"
    / "sample_notice.txt"
)

if not input_file.exists():
    print("ERROR: Nie znaleziono pliku:", input_file)
    raise SystemExit(1)

text = input_file.read_text(encoding="utf-8")
lines = text.splitlines()

print("PLIK ZOSTAŁ ODCZYTANY")
print("Liczba linii:", len(lines))
print("Ścieżka:", input_file)

first_line = next(
    (line.strip() for line in lines if line.strip()),
    ""
)

print("\nPIERWSZA NIEPUSTA LINIA:")
print(repr(first_line))

match = re.search(
    r"Ogłoszenie nr\s*(.*?)\s+z dnia\s+(\d{4}-\d{2}-\d{2})",
    first_line,
    flags=re.IGNORECASE
)

if match:
    notice_number = match.group(1).strip()
    publication_date = match.group(2)
else:
    notice_number = None
    publication_date = None


def get_value_after_label(lines, label):

    for i, line in enumerate(lines):

        if label.lower() in line.lower():

            for next_line in lines[i + 1:]:

                if next_line.strip():
                    return next_line.strip()

    return None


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


notice_data = {
    "notice_number": notice_number,
    "publication_date": publication_date,
    "title": title,
    "organization": organization,
    "voivodeship": voivodeship
}


print("\n================================")
print("EXTRACTED NOTICE DATA")
print("================================\n")

for field, value in notice_data.items():

    print(f"{field}: {value}")

print("\n================================")
print("KONIEC EKSTRAKCJI")
print("================================")


output_folder = project_root / "data" / "processed"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "notices.csv"

# Zapis danych do CSV
with open(output_file, "w", newline="", encoding="utf-8-sig") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=notice_data.keys()
    )

    writer.writeheader()
    writer.writerow(notice_data)

print("\nCSV FILE SAVED:")
print(output_file)
