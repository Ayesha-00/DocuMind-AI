
import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types


# --------------------------------------------------
# 1. INITIALIZE GEMINI
# --------------------------------------------------

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = (
    genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(
            timeout=30000,
            retry_options=types.HttpRetryOptions(
                attempts=1
            )
        )
    )
    if api_key else None
)
# --------------------------------------------------
# 2. GENERATE INVOICE SUMMARY
# --------------------------------------------------

def generate_invoice_summary(invoice_data, validation_results):

    # Check whether Gemini is configured
    if client is None:
        return {
            "success": False,
            "summary": None,
            "message": (
                "Gemini AI Summary is unavailable because "
                "the API key was not found. Please check your .env file."
            )
        }

    invoice_information = json.dumps(
        invoice_data,
        indent=4,
        default=str
    )

    validation_information = json.dumps(
        validation_results,
        indent=4,
        default=str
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

    try:
        response = client.interactions.create(
            model="gemini-3.8-flash",
            input=prompt
        )

        summary = response.output_text

        if not summary:
            return {
                "success": False,
                "summary": None,
                "message": (
                    "Gemini did not return a summary. "
                    "Your invoice processing can continue normally."
                )
            }

        return {
            "success": True,
            "summary": summary,
            "message": None
        }

    except Exception as error:

        error_message = str(error).upper()

        if "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:
            message = (
                "Gemini AI Summary is temporarily unavailable "
                "because the API usage quota has been exceeded. "
                "Please try again after the quota resets."
            )

        elif "503" in error_message or "UNAVAILABLE" in error_message:
            message = (
                "Gemini AI Summary is temporarily unavailable "
                "because the service is experiencing high demand. "
                "Please try again later."
            )

        elif "TIMEOUT" in error_message or "DEADLINE_EXCEEDED" in error_message:
            message = (
                "Gemini AI Summary timed out. "
                "Please try again later."
            )

        else:
            message = (
                "Gemini AI Summary could not be generated "
                "because of a temporary API or connection error. "
                "Your invoice processing can continue normally."
            )

        print("Gemini API Error:", error)

        return {
            "success": False,
            "summary": None,
            "message": message
        }
