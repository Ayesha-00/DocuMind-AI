
import re


def extract_line_items(text):
    """
    Extract service/product descriptions and their amounts.
    Handles descriptions and amounts on the same or separate lines.
    """

    line_items = []
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    pending_description = None

    for line in lines:

        # Ignore invoice headings and financial summary fields
        if re.match(
            r"^(subtotal|tax|total|amount|description)\b",
            line,
            re.IGNORECASE
        ):
            pending_description = None
            continue

        # Case 1: Description and amount on the same line
        same_line = re.match(
            r"^(.+?)\s+Rs\.?\s*([\d,]+(?:\.\d{1,2})?)$",
            line,
            re.IGNORECASE
        )

        if same_line:
            description = same_line.group(1).strip()
            amount = same_line.group(2).replace(",", "")

            line_items.append({
                "description": description,
                "amount": float(amount)
            })

            pending_description = None
            continue

        # Case 2: Amount appears on a separate line
        separate_amount = re.match(
            r"^Rs\.?\s*([\d,]+(?:\.\d{1,2})?)$",
            line,
            re.IGNORECASE
        )

        if separate_amount and pending_description:
            amount = separate_amount.group(1).replace(",", "")

            line_items.append({
                "description": pending_description,
                "amount": float(amount)
            })

            pending_description = None
            continue

        # A line without an amount may be a description
        if not re.match(
            r"^(bill to|vendor|invoice|due date|currency|payment status)\b",
            line,
            re.IGNORECASE
        ):
            pending_description = line
        else:
            pending_description = None

    return line_items


def extract_invoice_data(text):
    """
    Extract important invoice information from raw text.
    """

    invoice_data = {}

    # 1. Vendor
    # Stop extraction when another invoice field label appears.
    vendor = re.search(
        r"Vendor\s*:\s*(.*?)(?=\s*\b(?:Invoice\s*Number|"
        r"Invoice\s*Date|Due\s*Date|Bill\s*To|Subtotal|Tax|"
        r"Total\s*Amount|Payment\s*Status|Currency)\s*:|$)",
        text,
        re.IGNORECASE | re.DOTALL
    )

    vendor_value = vendor.group(1).strip() if vendor else None

    invoice_data["vendor"] = (
        vendor_value if vendor_value else None
    )

    # 2. Invoice number
    invoice_number = re.search(
        r"Invoice\s*Number\s*:\s*(.+)",
        text,
        re.IGNORECASE
    )

    invoice_data["invoice_number"] = (
        invoice_number.group(1).strip() if invoice_number else None
    )

    # 3. Invoice date
    invoice_date = re.search(
        r"Invoice\s*Date\s*:\s*(.+)",
        text,
        re.IGNORECASE
    )

    invoice_data["invoice_date"] = (
        invoice_date.group(1).strip() if invoice_date else None
    )

    # 4. Due date
    due_date = re.search(
        r"Due\s*Date\s*:\s*(.+)",
        text,
        re.IGNORECASE
    )

    invoice_data["due_date"] = (
        due_date.group(1).strip() if due_date else None
    )

    # 5. Bill To
    bill_to = re.search(
        r"Bill\s*To\s*:\s*(.+)",
        text,
        re.IGNORECASE
    )

    invoice_data["bill_to"] = (
        bill_to.group(1).strip() if bill_to else None
    )

    # 6. Subtotal
    subtotal = re.search(
        r"Subtotal\s*:\s*Rs\.?\s*([\d,]+)",
        text,
        re.IGNORECASE
    )

    invoice_data["subtotal"] = (
        int(subtotal.group(1).replace(",", "")) if subtotal else None
    )

    # 7. Tax
    tax = re.search(
        r"Tax.*?:\s*Rs\.?\s*([\d,]+)",
        text,
        re.IGNORECASE
    )

    invoice_data["tax"] = (
        int(tax.group(1).replace(",", "")) if tax else None
    )

    # 8. Total amount
    total = re.search(
        r"Total\s*Amount\s*:\s*Rs\.?\s*([\d,]+)",
        text,
        re.IGNORECASE
    )

    invoice_data["total_amount"] = (
        int(total.group(1).replace(",", "")) if total else None
    )

    # 9. Payment status
    payment_status = re.search(
        r"Payment\s*Status\s*:\s*(Paid|Unpaid|Pending|Partially\s+Paid)\b",
        text,
        re.IGNORECASE
    )

    invoice_data["payment_status"] = (
        payment_status.group(1).strip().title()
        if payment_status else None
    )

    # 10. Currency
    currency = re.search(
        r"Currency\s*:\s*(.+)",
        text,
        re.IGNORECASE
    )

    invoice_data["currency"] = (
        currency.group(1).strip() if currency else None
    )

    # 11. Line items
    invoice_data["line_items"] = extract_line_items(text)

    return invoice_data
