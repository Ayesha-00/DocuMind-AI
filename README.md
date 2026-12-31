# DocuMind AI

### An Agentic Multimodal AI System for Intelligent Business Document Processing

## Overview

DocuMind AI is an AI-powered business document processing application designed to automate invoice information extraction, validation, analysis, and summarization.

The system allows users to upload invoices in PDF and image formats. It combines Computer Vision, OCR, Natural Language Processing, Generative AI, and Agentic AI orchestration to extract relevant information, verify invoice data, identify potential issues, and generate natural-language summaries.

## Key Features

- **Multimodal Document Processing:** Supports PDF, JPG, JPEG, and PNG invoices.
- **Optical Character Recognition:** Uses EasyOCR and OpenCV to extract text from scanned documents and images.
- **Information Extraction:** Identifies vendor details, invoice numbers, dates, amounts, payment status, and line items.
- **Automated Data Validation:** Checks required fields, financial calculations, and invoice date sequences.
- **Duplicate Detection:** Identifies duplicate invoices and prevents duplicate records from being saved.
- **AI-Powered Summarization:** Uses Google Gemini to generate natural-language invoice summaries.
- **Agentic Workflow:** Uses LangGraph to coordinate invoice extraction and validation steps.
- **Database Management:** Stores invoice information using SQLite.
- **Analytics Dashboard:** Presents invoice metrics, payment status, financial summaries, and vendor analytics.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| User Interface | Streamlit |
| Computer Vision and OCR | OpenCV, EasyOCR |
| PDF Processing | PyMuPDF |
| Information Extraction | Python, Regular Expressions |
| Generative AI | Google Gemini API |
| Agent Orchestration | LangGraph |
| Database | SQLite |
| Data Analysis | Pandas |
| Data Visualization | Plotly |

## System Workflow

1. **Document Upload:** The user uploads an invoice in PDF or image format.
2. **Text Extraction:** The document processor extracts text using PDF processing or OCR.
3. **Information Extraction:** Relevant invoice fields and line items are identified.
4. **Agent Orchestration:** LangGraph coordinates the extraction and validation workflow.
5. **Data Validation:** Financial calculations, required fields, and date sequences are checked.
6. **Database Storage:** Valid invoices are saved to the SQLite database, with duplicate detection.
7. **AI Summarization:** Google Gemini generates a natural-language invoice summary.
8. **Analytics:** Saved invoice records are used to generate dashboard metrics and visualizations.

## Project Structure

```text
DocuMind-AI/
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
│   ├── test_ocr.py
│   ├── test_information_extractor.py
│   ├── test_data_validator.py
│   ├── test_database.py
│   ├── test_ai_assistant.py
│   ├── test_agent_orchestrator.py
│   └── test_analytics.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Ayesha-00/DocuMind-AI.git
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

Create a `.env` file in the project root directory and add:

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

The project includes individual tests for its major components:

| Test Module | Purpose |
|---|---|
| `test_ocr.py` | Document text extraction |
| `test_information_extractor.py` | Invoice field extraction |
| `test_data_validator.py` | Financial and date validation |
| `test_database.py` | Database operations and duplicate detection |
| `test_ai_assistant.py` | AI-powered invoice summaries |
| `test_agent_orchestrator.py` | LangGraph workflow |
| `test_analytics.py` | Invoice analytics |

Run individual tests from the project root:

```bash
python -m tests.test_ocr
python -m tests.test_information_extractor
python -m tests.test_data_validator
python -m tests.test_database
python -m tests.test_ai_assistant
python -m tests.test_agent_orchestrator
python -m tests.test_analytics
```

Some tests may require a configured Gemini API key or access to the external API.

## Limitations

- Extraction accuracy depends on document quality, image clarity, and invoice layout.
- Low-quality, blurred, or heavily distorted documents may not produce reliable text extraction.
- Invoice information extraction is designed around supported invoice patterns and may require adaptation for unfamiliar formats.
- AI summary generation depends on the availability and response time of the Gemini API.

## Future Improvements

- Improved preprocessing for low-quality and tilted invoice images.
- Support for additional business document formats.
- Enhanced information extraction using advanced NLP models.
- More comprehensive financial analytics and reporting.
- Improved AI response speed and reliability.

## Project Status

The core invoice processing workflow, OCR-based document extraction, information extraction, financial validation, database integration, AI summarization, LangGraph orchestration, and analytics dashboard have been implemented and tested.

---

**DocuMind AI — Making business document processing smarter and more efficient.**