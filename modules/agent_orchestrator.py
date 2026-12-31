
from typing import TypedDict, Any

from langgraph.graph import StateGraph, START, END

from modules.information_extractor import extract_invoice_data
from modules.data_validator import validate_invoice


# 1. DEFINE WORKFLOW STATE

class InvoiceWorkflowState(TypedDict):
    extracted_text: str
    invoice_data: dict[str, Any]
    validation_results: list[dict[str, Any]]


# 2. INFORMATION EXTRACTION NODE

def extract_information(state: InvoiceWorkflowState):
    """
    Extract structured invoice information
    from the document's extracted text.
    """

    invoice_data = extract_invoice_data(
        state["extracted_text"]
    )

    return {
        "invoice_data": invoice_data
    }


# 3. DATA VALIDATION NODE

def validate_information(state: InvoiceWorkflowState):
    """
    Validate the extracted invoice information.
    """

    validation_results = validate_invoice(
        state["invoice_data"]
    )

    return {
        "validation_results": validation_results
    }


# 4. BUILD LANGGRAPH WORKFLOW

workflow = StateGraph(InvoiceWorkflowState)

workflow.add_node(
    "extract_information",
    extract_information
)

workflow.add_node(
    "validate_information",
    validate_information
)


# 5. DEFINE WORKFLOW CONNECTIONS

workflow.add_edge(
    START,
    "extract_information"
)

workflow.add_edge(
    "extract_information",
    "validate_information"
)

workflow.add_edge(
    "validate_information",
    END
)


# 6. COMPILE WORKFLOW

invoice_workflow = workflow.compile()


# 7. FUNCTION TO RUN THE WORKFLOW

def process_invoice(extracted_text: str):
    """
    Run the complete invoice processing workflow.
    """

    initial_state = {
        "extracted_text": extracted_text,
        "invoice_data": {},
        "validation_results": []
    }

    result = invoice_workflow.invoke(initial_state)

    return result
