
import os
import json

from dotenv import load_dotenv
from google import genai


# --------------------------------------------------
# 1. INITIALIZE GEMINI
# --------------------------------------------------

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "Gemini API key not found. Please check your .env file."
    )

client = genai.Client(api_key=api_key)


# --------------------------------------------------
# 2. GENERATE INVOICE SUMMARY
# --------------------------------------------------

def generate_invoice_summary(invoice_data, validation_results):

    invoice_information = json.dumps(
        invoice_data,
        indent=4
    )

    validation_information = json.dumps(
        validation_results,
        indent=4
    )

    prompt = f"""
    You are an intelligent business invoice assistant.

    Analyze the following extracted invoice information.

    INVOICE INFORMATION:
    {invoice_information}

    VALIDATION RESULTS:
    {validation_information}

    Your tasks:

    1. Summarize the invoice in simple, professional language.
    2. Mention the vendor, invoice number, invoice date,
       due date, subtotal, tax, total amount and payment status.
    3. Briefly explain the validation results.
    4. Explain any failed or warning checks.
    5. Suggest what the user should review if problems exist.

    Important instructions:

    - Only use the information provided above.
    - Do not invent missing information.
    - Do not assume an invoice is paid.
    - Distinguish verified and missing information.
    - Do not approve or authorize payments.
    - Keep the response concise and professional.
    """

    response = client.interactions.create(
        model="gemini-3.8-flash",
        input=prompt
    )

    return response.output_text
