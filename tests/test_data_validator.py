from modules.information_extractor import extract_invoice_data
from modules.data_validator import (
    validate_financials,
    validate_required_fields,
    validate_dates
)
from modules.data_validator import validate_invoice
sample_text = """
SAMPLE BUSINESS INVOICE

Vendor: TechNova Solutions
Invoice Number: INV-2026-001
Invoice Date: 20 December 2026
Due Date: 30 December 2026

Bill To: ABC Enterprises

Description
Amount
Software Development Services Rs. 50,000
Technical Support
Rs. 10,000

Subtotal: Rs. 60,000
Tax (10%): Rs. 6,000
Total Amount: Rs. 66,000

Payment Status: Unpaid
Currency: PKR
"""

# Extract invoice information
invoice_data = extract_invoice_data(sample_text)

# Run all validations together
validation_results = validate_invoice(invoice_data)

print("\n========== UNIFIED VALIDATION REPORT ==========")

for result in validation_results:

    print(f"\nCheck: {result['check']}")
    print(f"Status: {result['status']}")
    print(f"Message: {result['message']}")