
from modules.document_processor import extract_text_from_pdf
from modules.agent_orchestrator import process_invoice


# 1. Extract text from the sample PDF
file_path = "data/sample_invoice_01.pdf"

with open(file_path, "rb") as pdf_file:
    extracted_text = extract_text_from_pdf(pdf_file)


# 2. Check whether text was extracted
print("\n===== EXTRACTED TEXT CHECK =====")
print("Text length:", len(extracted_text))
print(extracted_text[:500])

if not extracted_text.strip():
    raise ValueError("No text was extracted from the PDF!")


# 3. Run LangGraph workflow
result = process_invoice(extracted_text)


# 4. Display extracted invoice information
print("\n===== EXTRACTED INVOICE DATA =====")

for key, value in result["invoice_data"].items():
    print(f"{key}: {value}")


# 5. Display validation results
print("\n===== VALIDATION RESULTS =====")

for check in result["validation_results"]:
    print(
        f"{check['status']}: "
        f"{check['check']} - "
        f"{check['message']}"
    )
