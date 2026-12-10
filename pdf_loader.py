import fitz

def load_pdf(file_path):
    text = ""

    pdf = fitz.open(file_path)

    for page in pdf:
        text += page.get_text()

    pdf.close()

    return text


if __name__ == "__main__":
    text = load_pdf("sample.pdf")

    print("PDF Text Extracted Successfully!")
    print(text[:1000])