import sqlite3

from pathlib import Path

DB_PATH = Path("data/documind.db")

with sqlite3.connect(DB_PATH) as conn:

    conn.execute("""
        UPDATE invoices
        SET payment_status = 'Unpaid'
        WHERE invoice_number = 'INV-2026-002'
    """)

    conn.commit()

print("Payment status corrected successfully!")