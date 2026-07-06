from vector_store import create_vector_store


def main():
    pdf_path = "../data/data.pdf"

    create_vector_store(pdf_path)


if __name__ == "__main__":
    main()