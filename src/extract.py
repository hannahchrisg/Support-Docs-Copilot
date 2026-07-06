import fitz


def extract_text(pdf_path):
    """
    Extract text page by page.

    Returns:
        list:
        [
            {
                "page": 1,
                "text": "..."
            },
            ...
        ]
    """

    doc = fitz.open(pdf_path)

    pages = []

    for page_number, page in enumerate(doc, start=1):

        pages.append(
            {
                "page": page_number,
                "text": page.get_text()
            }
        )

    doc.close()

    return pages


if __name__ == "__main__":

    pdf_path = "../data/data.pdf"

    pages = extract_text(pdf_path)

    for page in pages:

        print(f"\n----- Page {page['page']} -----\n")

        print(page["text"][:300])