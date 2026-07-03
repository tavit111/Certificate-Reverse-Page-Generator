from PyPDF2 import PdfReader, PdfWriter

INPUT_PDF = "input.pdf"        # Indput pdf (last page will be repeated)
OUTPUT_PDF = "combined.pdf"    # Output pdf


def combine_pdf_with_last_page_insert(input_pdf_path, output_path):
    reader = PdfReader(input_pdf_path)
    writer = PdfWriter()

    total_pages = len(reader.pages)

    if total_pages < 2:
        print("PDF must have at least 2 pages.")
        return

    # Last page will be inserted to every second page
    insert_page = reader.pages[-1]

    # All pages except last
    main_pages = reader.pages[:-1]

    for page in main_pages:
        writer.add_page(page)
        writer.add_page(insert_page)


    with open(output_path, "wb") as f:
        writer.write(f)

    print(f"Done! File saved as: {output_path}")


if __name__ == "__main__":
    combine_pdf_with_last_page_insert(INPUT_PDF, OUTPUT_PDF)
