import fitz
import os


def extract_text_from_pdf(pdf_path):
    """
    Extract text from a PDF file.
    """

    text = ""

    try:
        document = fitz.open(pdf_path)

        for page_number, page in enumerate(document):
            page_text = page.get_text("text")

            if page_text.strip():
                text += page_text + "\n"

        document.close()

        return text

    except Exception as error:
        print(f"Error reading PDF: {error}")
        return ""


def process_all_pdfs(folder_path="books"):
    """
    Read all PDF files from the books folder.
    """

    all_documents = []

    if not os.path.exists(folder_path):
        print("Books folder not found!")
        return all_documents

    for filename in os.listdir(folder_path):

        if filename.lower().endswith(".pdf"):

            pdf_path = os.path.join(folder_path, filename)

            print(f"Processing: {filename}")

            extracted_text = extract_text_from_pdf(pdf_path)

            if extracted_text.strip():

                all_documents.append({
                    "filename": filename,
                    "text": extracted_text
                })

                print(f"Successfully processed: {filename}")

            else:
                print(f"No text extracted from: {filename}")

    return all_documents