
from modules.ai_assistant import generate_invoice_summary


# Sample invoice information
invoice_data = {
    "vendor": "TechNova Solutions",
    "invoice_number": "INV-2026-003",
    "invoice_date": "20 December 2026",
    "due_date": "30 December 2026",
    "bill_to": "ABC Enterprises",
    "subtotal": 60000,
    "tax": 6000,
    "total_amount": 66000,
    "payment_status": "Unpaid",
    "currency": "PKR",
    "line_items": [
        {
            "description": "Software Development Services",
            "amount": 50000
        },
        {
            "description": "Technical Support",
            "amount": 10000
        }
    ]
}


# Sample validation results
validation_results = [
    {
        "check": "Required Fields",
        "status": "PASS",
        "message": "All essential invoice fields are available."
    },
    {
        "check": "Subtotal + Tax = Total",
        "status": "PASS",
        "message": "Financial totals are consistent."
    },
    {
        "check": "Line Items = Subtotal",
        "status": "PASS",
        "message": "Line-item amounts match the subtotal."
    }
]


print("Generating AI invoice summary...\n")

summary = generate_invoice_summary(
    invoice_data,
    validation_results
)

print("========== GEMINI AI SUMMARY ==========")
print(summary)
