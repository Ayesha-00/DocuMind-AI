# DocuMind AI
### An Agentic Multimodal AI System for Intelligent Business Document Processing

## Overview

DocuMind AI is an intelligent business document processing system designed to automate the extraction, validation, analysis, and summarization of invoice information.

The application allows users to upload invoices in PDF and image formats. It uses OCR, Natural Language Processing, Generative AI, and Agentic AI workflows to extract relevant information, validate financial data, identify potential issues, and generate meaningful invoice summaries.

## Key Features

- **Multimodal Document Processing:** Supports PDF, JPG, JPEG, and PNG invoices.
- **Optical Character Recognition (OCR):** Extracts text from scanned documents and images.
- **Information Extraction:** Identifies vendor details, invoice numbers, dates, amounts, payment status, and line items.
- **Automated Data Validation:** Checks required fields, financial calculations, and invoice date sequences.
- **Duplicate Detection:** Prevents duplicate invoice records from being saved.
- **AI-Powered Summaries:** Generates natural-language invoice summaries using the Gemini API.
- **Agentic Workflow:** Uses LangGraph to orchestrate document extraction and validation.
- **Database Management:** Stores validated invoice records using SQLite.
- **Analytics Dashboard:** Displays invoice metrics, payment status, financial summaries, and vendor analytics.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| User Interface | Streamlit |
| Computer Vision & OCR | OpenCV, EasyOCR |
| Document Processing | PyMuPDF |
| NLP & Information Extraction | Python, Regular Expressions |
| Generative AI | Google Gemini API |
| Agentic AI | LangGraph |
| Database | SQLite |
| Data Analysis | Pandas |
| Visualization | Plotly |

## Project Structure

```text
DocuMind-AI/
│
├── app/
│
├── modules/
│   ├── document_processor.py
│   ├── information_extractor.py
│   ├── data_validator.py
│   ├── database_manager.py
│   ├── ai_assistant.py
│   ├── agent_orchestrator.py
│   └── analytics.py
│
├── tests/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/DocuMind-AI.git
cd DocuMind-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key.

**Important:** Never upload your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
streamlit run main.py
```

The application will open in your web browser.

## Testing

The project includes tests for its major components, including:

- OCR and document processing
- Invoice information extraction
- Financial and date validation
- Database operations
- AI-powered summaries
- Agent orchestration
- Invoice analytics

Run individual tests from the project root:

```bash
python -m tests.test_ocr
python -m tests.test_information_extractor
python -m tests.test_data_validator
python -m tests.test_agent_orchestrator
python -m tests.test_analytics
```

## Future Improvements

- Improved preprocessing for low-quality and tilted invoice images.
- Support for additional business document formats.
- Enhanced information extraction using advanced NLP models.
- More comprehensive financial analytics and reporting.
- Improved AI response speed and reliability.

## Project Status

The core invoice processing workflow, validation, database integration, AI summarization, agent orchestration, and analytics dashboard have been implemented and tested.

---

**DocuMind AI** — Making business document processing smarter and more efficient.
