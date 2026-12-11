from pypdf import PdfReader

file_path = "data/raw/regulations_2021.pdf"

reader = PdfReader(file_path)

print("PDF Document Validation")
print("Total pages:", len(reader.pages))

if len(reader.pages) >= 3:
    text = reader.pages[2].extract_text()
    print("\nExtracted Text:")
    print(text[:500] if text else "No text found")
else:
    print("PDF has fewer than 3 pages.")