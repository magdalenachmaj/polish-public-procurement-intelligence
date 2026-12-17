from bs4 import BeautifulSoup


def extract_text_from_html(html_content):
    """
    Extract readable text from HTML content.
    """

    if not html_content:
        return ""

    soup = BeautifulSoup(html_content, "html.parser")

    # Remove unnecessary HTML elements
    for element in soup(["style", "script", "head"]):
        element.decompose()

    # Extract readable text
    text = soup.get_text(separator="\n", strip=True)

    return text


if __name__ == "__main__":

    sample_html = """
    <html>
        <body>
            <h1>Ogłoszenie o zamówieniu</h1>
            <h2>SEKCJA I - ZAMAWIAJĄCY</h2>
            <p>Nazwa zamawiającego: Przykładowa instytucja</p>
        </body>
    </html>
    """

    extracted_text = extract_text_from_html(sample_html)

    print("EXTRACTED TEXT:")
    print(extracted_text)
