
import sqlite3
from pathlib import Path


# Database location
DB_PATH = Path("data/documind.db")


def init_db():
    """
    Create the database and required tables
    if they do not already exist.
    """

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("PRAGMA foreign_keys = ON")

        # Main invoice table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS invoices (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                vendor TEXT COLLATE NOCASE NOT NULL,

                invoice_number TEXT COLLATE NOCASE NOT NULL,

                invoice_date TEXT,

                due_date TEXT,

                bill_to TEXT,

                subtotal REAL,

                tax REAL,

                total_amount REAL,

                payment_status TEXT,

                currency TEXT,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                UNIQUE(vendor, invoice_number)
            )
        """)

        # Invoice line items table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS line_items (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                invoice_id INTEGER NOT NULL,

                description TEXT,

                amount REAL,

                FOREIGN KEY(invoice_id)
                    REFERENCES invoices(id)
                    ON DELETE CASCADE
            )
        """)


def save_invoice(invoice_data):
    """
    Save invoice information and line items.
    Prevent duplicate invoices.
    """

    vendor = invoice_data.get("vendor")
    invoice_number = invoice_data.get("invoice_number")

    if not vendor or not invoice_number:
        return False, "Vendor and invoice number are required."

    vendor = vendor.strip()
    invoice_number = invoice_number.strip()

    try:

        with sqlite3.connect(DB_PATH) as conn:

            conn.execute("PRAGMA foreign_keys = ON")

            cursor = conn.execute("""
                INSERT INTO invoices (
                    vendor,
                    invoice_number,
                    invoice_date,
                    due_date,
                    bill_to,
                    subtotal,
                    tax,
                    total_amount,
                    payment_status,
                    currency
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                vendor,
                invoice_number,
                invoice_data.get("invoice_date"),
                invoice_data.get("due_date"),
                invoice_data.get("bill_to"),
                invoice_data.get("subtotal"),
                invoice_data.get("tax"),
                invoice_data.get("total_amount"),
                invoice_data.get("payment_status"),
                invoice_data.get("currency")
            ))

            invoice_id = cursor.lastrowid

            # Save line items
            for item in invoice_data.get("line_items", []):

                conn.execute("""
                    INSERT INTO line_items (
                        invoice_id,
                        description,
                        amount
                    )
                    VALUES (?, ?, ?)
                """, (
                    invoice_id,
                    item.get("description"),
                    item.get("amount")
                ))

        return True, "Invoice saved successfully."

    except sqlite3.IntegrityError:
        return False, "Duplicate invoice detected. This invoice already exists."


def get_all_invoices():
    """
    Retrieve all saved invoices.
    """

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM invoices
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]


def get_invoice_count():
    """
    Return the total number of saved invoices.
    """

    with sqlite3.connect(DB_PATH) as conn:

        result = conn.execute("""
            SELECT COUNT(*) FROM invoices
        """).fetchone()

        return result[0]
