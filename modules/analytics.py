
import pandas as pd


def prepare_invoice_data(invoices):
    """
    Convert saved invoice records into a
    Pandas DataFrame and prepare the data
    for analytics.
    """

    if not invoices:
        return pd.DataFrame()

    df = pd.DataFrame(invoices)

    # Ensure important columns are available
    required_columns = [
        "vendor",
        "total_amount",
        "payment_status",
        "currency"
    ]

    for column in required_columns:
        if column not in df.columns:
            df[column] = None

    # Convert invoice amounts into numeric values
    df["total_amount"] = pd.to_numeric(
        df["total_amount"],
        errors="coerce"
    )

    # Standardize payment status
    df["payment_status"] = (
        df["payment_status"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
        .str.title()
    )

    # Standardize currency
    df["currency"] = (
        df["currency"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
        .str.upper()
    )

    return df


def calculate_invoice_metrics(df):
    """
    Calculate overall invoice statistics
    and prepare vendor and payment summaries.
    """

    if df.empty:
        return {
            "total_invoices": 0,
            "paid_invoices": 0,
            "unpaid_invoices": 0,
            "total_amount_by_currency": {},
            "vendor_summary": pd.DataFrame()
        }

    total_invoices = len(df)

    paid_invoices = (
        df["payment_status"] == "Paid"
    ).sum()

    unpaid_invoices = (
        df["payment_status"] == "Unpaid"
    ).sum()

    # Calculate total invoice value separately
    # for each currency.
    amount_summary = (
        df.dropna(subset=["total_amount"])
        .groupby("currency")["total_amount"]
        .sum()
    )

    total_amount_by_currency = amount_summary.to_dict()

    # Calculate invoice value by vendor and currency.
    vendor_summary = (
        df.dropna(subset=["total_amount"])
        .groupby(["vendor", "currency"], dropna=False)
        ["total_amount"]
        .sum()
        .reset_index()
        .sort_values("total_amount", ascending=False)
    )

    return {
        "total_invoices": total_invoices,
        "paid_invoices": int(paid_invoices),
        "unpaid_invoices": int(unpaid_invoices),
        "total_amount_by_currency": total_amount_by_currency,
        "vendor_summary": vendor_summary
    }
