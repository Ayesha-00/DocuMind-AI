
from modules.database_manager import get_all_invoices

from modules.analytics import (
    prepare_invoice_data,
    calculate_invoice_metrics
)


# 1. Retrieve saved invoices
invoices = get_all_invoices()
print("\n===== RAW DATABASE RECORDS =====")

for invoice in invoices:
    print(
        invoice["invoice_number"],
        "|",
        invoice["vendor"],
        "|",
        invoice["total_amount"],
        "|",
        repr(invoice["payment_status"])
    )


# 2. Prepare invoice data
df = prepare_invoice_data(invoices)


# 3. Calculate analytics
metrics = calculate_invoice_metrics(df)


# 4. Display results
print("\n===== DOCUMIND AI ANALYTICS =====")

print("Total Invoices:", metrics["total_invoices"])

print("Paid Invoices:", metrics["paid_invoices"])

print("Unpaid Invoices:", metrics["unpaid_invoices"])


print("\n===== TOTAL INVOICE VALUE =====")

for currency, amount in metrics["total_amount_by_currency"].items():
    print(f"{currency}: {amount:,.2f}")


print("\n===== VENDOR ANALYSIS =====")

print(metrics["vendor_summary"].to_string(index=False))
