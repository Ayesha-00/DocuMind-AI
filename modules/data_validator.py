
from decimal import Decimal, InvalidOperation
from datetime import datetime
import re


def to_decimal(value):
    """
    Convert monetary values into Decimal for accurate calculations.
    """

    if value is None:
        return None

    try:
        return Decimal(str(value).replace(",", ""))
    except (InvalidOperation, ValueError):
        return None


def validate_financials(invoice_data):
    """
    Validate invoice subtotal, tax, total, and line items.
    """

    results = []

    # Check 1: Subtotal + Tax = Total Amount

    subtotal = to_decimal(invoice_data.get("subtotal"))
    tax = to_decimal(invoice_data.get("tax"))
    total = to_decimal(invoice_data.get("total_amount"))

    if subtotal is None or tax is None or total is None:

        results.append({
            "check": "Subtotal + Tax = Total",
            "status": "WARNING",
            "message": "Missing or invalid financial values."
        })

    else:
        expected_total = subtotal + tax

        if expected_total == total:
            results.append({
                "check": "Subtotal + Tax = Total",
                "status": "PASS",
                "message": "Financial totals are consistent."
            })
        else:
            results.append({
                "check": "Subtotal + Tax = Total",
                "status": "FAIL",
                "message": (
                    f"Expected {expected_total}, "
                    f"but found {total}."
                )
            })

    # Check 2: Sum of Line Items = Subtotal

    line_items = invoice_data.get("line_items", [])

    if subtotal is None or not line_items:

        results.append({
            "check": "Line Items = Subtotal",
            "status": "WARNING",
            "message": "Subtotal or line items are missing."
        })

    else:
        item_amounts = [
            to_decimal(item.get("amount"))
            for item in line_items
        ]

        if any(amount is None for amount in item_amounts):
            results.append({
                "check": "Line Items = Subtotal",
                "status": "WARNING",
                "message": "One or more line-item amounts are invalid."
            })

        else:
            items_total = sum(item_amounts, Decimal("0"))

            if items_total == subtotal:
                results.append({
                    "check": "Line Items = Subtotal",
                    "status": "PASS",
                    "message": "Line-item amounts match the subtotal."
                })
            else:
                results.append({
                    "check": "Line Items = Subtotal",
                    "status": "FAIL",
                    "message": (
                        f"Line items total {items_total}, "
                        f"but subtotal is {subtotal}."
                    )
                })

    return results


def validate_required_fields(invoice_data):
    """
    Check whether essential invoice fields are available
    and contain meaningful values.
    """

    required_fields = [
        "vendor",
        "invoice_number",
        "invoice_date",
        "bill_to",
        "subtotal",
        "total_amount",
        "currency"
    ]

    missing_fields = []

    missing_placeholders = {
        "n/a",
        "na",
        "none",
        "null",
        "not provided",
        "missing"
    }

    for field in required_fields:

        value = invoice_data.get(field)

        if value is None:
            missing_fields.append(field)
            continue

        if isinstance(value, str):

            cleaned_value = value.strip()

            if not cleaned_value:
                missing_fields.append(field)
                continue

            if cleaned_value.lower() in missing_placeholders:
                missing_fields.append(field)
                continue

            # Prevent another field label from being
            # incorrectly accepted as the vendor.
            if field == "vendor" and re.match(
                r"^(invoice\s*number|invoice\s*date|due\s*date|"
                r"bill\s*to|subtotal|tax|total\s*amount|"
                r"payment\s*status|currency)\s*:",
                cleaned_value,
                re.IGNORECASE
            ):
                missing_fields.append(field)

    if missing_fields:
        return {
            "check": "Required Fields",
            "status": "FAIL",
            "message": (
                "Missing or invalid required information: "
                + ", ".join(missing_fields)
            )
        }

    return {
        "check": "Required Fields",
        "status": "PASS",
        "message": "All essential invoice fields are available."
    }


def validate_dates(invoice_data):
    """
    Validate invoice date and due date.
    """

    results = []

    invoice_date = invoice_data.get("invoice_date")
    due_date = invoice_data.get("due_date")

    date_formats = [
        "%d %B %Y",
        "%d %b %Y",
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%m/%d/%Y"
    ]

    def parse_date(date_value):

        if not date_value or not isinstance(date_value, str):
            return None

        for date_format in date_formats:
            try:
                return datetime.strptime(
                    date_value.strip(),
                    date_format
                ).date()

            except ValueError:
                continue

        return None

    parsed_invoice_date = parse_date(invoice_date)
    parsed_due_date = parse_date(due_date)

    # Check 1: Invoice Date

    if parsed_invoice_date is None:
        results.append({
            "check": "Invoice Date",
            "status": "WARNING",
            "message": "Invoice date is missing or invalid."
        })
    else:
        results.append({
            "check": "Invoice Date",
            "status": "PASS",
            "message": "Invoice date is valid."
        })

    # Check 2: Due Date

    if parsed_due_date is None:
        results.append({
            "check": "Due Date",
            "status": "WARNING",
            "message": "Due date is missing or invalid."
        })
    else:
        results.append({
            "check": "Due Date",
            "status": "PASS",
            "message": "Due date is valid."
        })

    # Check 3: Due Date vs Invoice Date

    if parsed_invoice_date and parsed_due_date:

        if parsed_due_date < parsed_invoice_date:
            results.append({
                "check": "Date Sequence",
                "status": "FAIL",
                "message": "Due date cannot be earlier than invoice date."
            })

        else:
            results.append({
                "check": "Date Sequence",
                "status": "PASS",
                "message": "Invoice and due dates are in the correct order."
            })

    return results


def validate_invoice(invoice_data):
    """
    Run all invoice validation checks and return
    one combined validation report.
    """

    results = []

    # Required field validation
    required_results = validate_required_fields(invoice_data)
    results.append(required_results)

    # Financial validation
    financial_results = validate_financials(invoice_data)
    results.extend(financial_results)

    # Date validation
    date_results = validate_dates(invoice_data)
    results.extend(date_results)

    return results
