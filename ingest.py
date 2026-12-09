from pathlib import Path

PDF_FOLDER = "data/raw"

pdfs = list(Path(PDF_FOLDER).glob("*.pdf"))

print(f"Found {len(pdfs)} PDF files")

for pdf in pdfs:
    print(pdf.name)