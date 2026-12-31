from modules.document_processor import (
    extract_text_from_pdf,
    extract_text_from_image
)

from modules.information_extractor import extract_invoice_data


# Test PDF
with open("data/sample_invoice_01.pdf", "rb") as pdf_file:
    pdf_text = extract_text_from_pdf(pdf_file)

pdf_data = extract_invoice_data(pdf_text)

print("\n========== PDF RESULTS ==========")

for key, value in pdf_data.items():
    print(f"{key}: {value}")


# Test PNG
with open("data/sample_invoice_01.png", "rb") as image_file:
    image_text = extract_text_from_image(image_file)

image_data = extract_invoice_data(image_text)

print("\n========== IMAGE RESULTS ==========")

for key, value in image_data.items():
    print(f"{key}: {value}")