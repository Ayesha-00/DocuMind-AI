
from modules.database_manager import (
    init_db,
    save_invoice,
    get_all_invoices,
    get_invoice_count
)


# Sample invoice for testing
invoice_data = {
    "vendor": "TechNova Solutions",
    "invoice_number": "INV-2026-001",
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


# Initialize database
init_db()

print("Database initialized successfully!")

# First insertion
success, message = save_invoice(invoice_data)

print("\nFirst insertion:")
print(message)

# Attempt duplicate insertion
success, message = save_invoice(invoice_data)

print("\nSecond insertion:")
print(message)

# Display saved invoices
print("\n========== SAVED INVOICES ==========")

for invoice in get_all_invoices():
    print(invoice)

print("\nTotal saved invoices:", get_invoice_count())
