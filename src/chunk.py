from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_text(text):
    """
    Split the extracted text into overlapping chunks.

    Args:
        text (str): Extracted PDF text.

    Returns:
        list: List of text chunks.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        length_function=len,
        is_separator_regex=False,
    )

    chunks = splitter.split_text(text)

    return chunks


# Test the file directly
if __name__ == "__main__":

    from extract import extract_text

    pdf_path = "../data/data.pdf"

    text = extract_text(pdf_path)

    chunks = chunk_text(text)

    print(f"Total Chunks: {len(chunks)}")

    print("\nFirst Chunk:\n")
    print(chunks[0])

    print("\nSecond Chunk:\n")
    print(chunks[1])