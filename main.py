
import streamlit as st
import pandas as pd
import plotly.express as px

from modules.document_processor import (
    extract_text_from_pdf,
    extract_text_from_image
)

from modules.agent_orchestrator import process_invoice

from modules.database_manager import (
    init_db,
    save_invoice,
    get_all_invoices,
    get_invoice_count
)

from modules.ai_assistant import generate_invoice_summary

from modules.analytics import (
    prepare_invoice_data,
    calculate_invoice_metrics
)


# --------------------------------------------------
# 1. STREAMLIT PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📄",
    layout="wide"
)


# --------------------------------------------------
# 2. INITIALIZE DATABASE
# --------------------------------------------------

init_db()


# --------------------------------------------------
# 3. APPLICATION HEADER
# --------------------------------------------------

st.title("📄 DocuMind AI")

st.subheader(
    "An Agentic Multimodal AI System for "
    "Intelligent Business Document Processing"
)

st.write(
    "Upload your business invoices and let DocuMind AI "
    "extract, validate, analyze, and summarize invoice information."
)

st.divider()


# --------------------------------------------------
# 4. DATABASE OVERVIEW
# --------------------------------------------------

total_saved_invoices = get_invoice_count()

st.metric(
    label="Total Saved Invoices",
    value=total_saved_invoices
)

st.divider()


# --------------------------------------------------
# 5. DOCUMENT UPLOAD
# --------------------------------------------------

st.header("Upload Invoice")

uploaded_file = st.file_uploader(
    "Choose an invoice document",
    type=["pdf", "jpg", "jpeg", "png"]
)


if uploaded_file is not None:

    st.success(
        f"Uploaded successfully: {uploaded_file.name}"
    )

    file_extension = uploaded_file.name.split(".")[-1].lower()


    # --------------------------------------------------
    # 6. DOCUMENT PROCESSING / OCR
    # --------------------------------------------------

    st.header("Document Processing")

    with st.spinner("Extracting text from document..."):

        if file_extension == "pdf":

            extracted_text = extract_text_from_pdf(
                uploaded_file
            )

        else:

            extracted_text = extract_text_from_image(
                uploaded_file
            )


    if not extracted_text or not extracted_text.strip():

        st.error(
            "No text could be extracted from this document. "
            "Please upload a clearer invoice."
        )

    else:

        st.success("Text extracted successfully!")

        with st.expander("View Extracted Text"):

            st.text(extracted_text)


        # --------------------------------------------------
        # 7. LANGGRAPH AGENT ORCHESTRATOR
        # --------------------------------------------------

        st.divider()

        st.header("AI Agent Processing")

        with st.spinner(
            "Agent is extracting and validating invoice information..."
        ):

            workflow_result = process_invoice(
                extracted_text
            )

        invoice_data = workflow_result["invoice_data"]

        validation_results = workflow_result[
            "validation_results"
        ]

        st.success(
            "Invoice extraction and validation completed!"
        )


        # --------------------------------------------------
        # 8. DISPLAY EXTRACTED INVOICE INFORMATION
        # --------------------------------------------------

        st.divider()

        st.header("Extracted Invoice Information")

        col1, col2 = st.columns(2)

        with col1:

            st.write("**Vendor:**", invoice_data.get("vendor"))

            st.write(
                "**Invoice Number:**",
                invoice_data.get("invoice_number")
            )

            st.write(
                "**Invoice Date:**",
                invoice_data.get("invoice_date")
            )

            st.write(
                "**Due Date:**",
                invoice_data.get("due_date")
            )

            st.write(
                "**Bill To:**",
                invoice_data.get("bill_to")
            )

        with col2:

            st.write(
                "**Subtotal:**",
                invoice_data.get("subtotal")
            )

            st.write(
                "**Tax:**",
                invoice_data.get("tax")
            )

            st.write(
                "**Total Amount:**",
                invoice_data.get("total_amount")
            )

            st.write(
                "**Payment Status:**",
                invoice_data.get("payment_status")
            )

            st.write(
                "**Currency:**",
                invoice_data.get("currency")
            )


        # --------------------------------------------------
        # 9. DISPLAY LINE ITEMS
        # --------------------------------------------------

        st.subheader("Invoice Line Items")

        line_items = invoice_data.get("line_items", [])

        if line_items:

            line_items_df = pd.DataFrame(line_items)

            st.dataframe(
                line_items_df,
                use_container_width=True
            )

        else:

            st.info("No line items were extracted.")


        # --------------------------------------------------
        # 10. INVOICE VALIDATION
        # --------------------------------------------------

        st.divider()

        st.header("Invoice Validation Results")

        passed_checks = 0
        failed_checks = 0
        warning_checks = 0

        for result in validation_results:

            check_name = result.get(
                "check",
                "Validation Check"
            )

            status = str(
                result.get("status", "")
            ).upper()

            message = result.get(
                "message",
                ""
            )

            if status == "PASS":

                st.success(
                    f"PASS: {check_name} - {message}"
                )

                passed_checks += 1

            elif status == "FAIL":

                st.error(
                    f"FAIL: {check_name} - {message}"
                )

                failed_checks += 1

            elif status == "WARNING":

                st.warning(
                    f"WARNING: {check_name} - {message}"
                )

                warning_checks += 1

            else:

                st.info(
                    f"{check_name}: {message}"
                )


        # --------------------------------------------------
        # 11. GEMINI AI ASSISTANT
        # --------------------------------------------------

        
        # --------------------------------------------------
        # 11. GEMINI AI ASSISTANT
        # --------------------------------------------------

        st.divider()

        st.header("AI Invoice Summary")

        st.write(
            "Generate an AI-powered summary and explanation "
            "of your invoice using Gemini."
        )

        if st.button("Generate AI Summary"):

            with st.spinner(
                "Gemini is analyzing your invoice..."
            ):

                result = generate_invoice_summary(
                    invoice_data,
                    validation_results
                )

            if result["success"]:

                st.success(
                    "AI Summary Generated Successfully!"
                )

                st.markdown(result["summary"])

            else:

                st.warning(result["message"])

                st.info(
                    "Your invoice extraction and validation "
                    "are complete. You can still save the invoice "
                    "and view your analytics."
                )



        # --------------------------------------------------
        # 12. SAVE INVOICE TO DATABASE
        # --------------------------------------------------

        st.divider()

        st.header("Save Invoice")

        if st.button("Save Invoice to Database"):

            try:

                if failed_checks > 0:

                    st.warning(
                        "This invoice has failed validation checks. "
                        "Please review the issues before saving."
                    )

                else:

                    save_invoice(invoice_data)

                    st.success(
                        "Invoice saved successfully!"
                    )

            except Exception as error:

                st.error(
                    f"Unable to save invoice: {error}"
                )


# --------------------------------------------------
# 13. ANALYTICS DASHBOARD
# --------------------------------------------------

st.divider()

st.header("📊 Invoice Analytics Dashboard")

invoices = get_all_invoices()

if invoices:

    df = prepare_invoice_data(invoices)

    metrics = calculate_invoice_metrics(df)


    # --------------------------------------------------
    # KPI METRICS
    # --------------------------------------------------

    st.subheader("Overview")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Total Invoices",
            metrics["total_invoices"]
        )

    with col2:

        st.metric(
            "Paid Invoices",
            metrics["paid_invoices"]
        )

    with col3:

        st.metric(
            "Unpaid Invoices",
            metrics["unpaid_invoices"]
        )


    # --------------------------------------------------
    # TOTAL INVOICE VALUE
    # --------------------------------------------------

    st.subheader("Total Invoice Value")

    currency_totals = metrics["total_amount_by_currency"]

    if currency_totals:

        for currency, amount in currency_totals.items():

            st.metric(
                label=currency,
                value=f"{currency} {amount:,.2f}"
            )

    else:

        st.info("No invoice amount data available.")


    # --------------------------------------------------
    # PAYMENT STATUS CHART
    # --------------------------------------------------

    st.divider()

    st.subheader("Payment Status Distribution")

    if "payment_status" in df.columns:

        payment_counts = (
            df["payment_status"]
            .fillna("Unknown")
            .value_counts()
            .reset_index()
        )

        payment_counts.columns = [
            "Payment Status",
            "Number of Invoices"
        ]

        if not payment_counts.empty:

            fig_payment = px.pie(
                payment_counts,
                names="Payment Status",
                values="Number of Invoices",
                title="Paid vs Unpaid Invoices",
                hole=0.4
            )

            st.plotly_chart(
                fig_payment,
                use_container_width=True
            )


    # --------------------------------------------------
    # VENDOR ANALYSIS
    # --------------------------------------------------

    st.divider()

    st.subheader("Invoice Value by Vendor")

    vendor_summary = metrics["vendor_summary"]

    if vendor_summary is not None and not vendor_summary.empty:

        fig_vendor = px.bar(
            vendor_summary,
            x="vendor",
            y="total_amount",
            title="Total Invoice Value by Vendor",
            labels={
                "vendor": "Vendor",
                "total_amount": "Total Invoice Value"
            },
            text_auto=True
        )

        st.plotly_chart(
            fig_vendor,
            use_container_width=True
        )

    else:

        st.info("No vendor analysis data available.")


else:

    st.info(
        "No saved invoices available yet. "
        "Upload and save an invoice to view analytics."
    )


# --------------------------------------------------
# 14. SAVED INVOICE RECORDS
# --------------------------------------------------

st.divider()

st.header("Saved Invoice Records")

if invoices:

    st.dataframe(
        df,
        use_container_width=True
    )

else:

    st.info("No invoice records found in the database.")


# --------------------------------------------------
# END OF APPLICATION
# --------------------------------------------------
