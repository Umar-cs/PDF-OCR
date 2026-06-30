# PDF OCR Extractor

A Streamlit app for extracting structured information and tables from PDF files.

This project is designed for users who want to upload PDFs and quickly pull out key document fields along with tabular content. It uses PyMuPDF for text extraction and Tabula for table parsing, making it useful for semi-structured business documents such as invoices, statements, and reports.

## Why this project?

Many PDFs contain useful business data, but pulling that information manually is slow and repetitive. This project provides a lightweight interface for uploading a PDF and extracting readable fields plus tables in one workflow.

## Features

- Upload PDF files through a Streamlit interface
- Extract basic fields from the document text
- Detect invoice-related values such as date, subtotal, tax, and balance
- Extract tables from PDF pages using Tabula
- Display extracted results directly in the browser

## Tech Stack

- Python
- Streamlit
- PyMuPDF (`fitz`)
- Tabula
- Pandas

## How It Works

1. The user uploads a PDF file.
2. The app reads text from the first page using PyMuPDF.
3. It scans for known labels such as `DATE`, `Subtotal`, `Tax`, and `BALANCE`.
4. It uses Tabula to extract tables across the PDF.
5. Results are shown in the app for quick review.

## Installation

### Prerequisites

- Python 3.10+
- Java installed for Tabula

### Setup

```bash
pip install -r requirements.txt
streamlit run pdf_ocr.py
```

## Example Use Cases

- Extract tables from financial PDFs
- Review invoice summaries quickly
- Pull structured content from uploaded reports
- Prototype document data extraction workflows

## Project Description for GitHub

Use this as the short repository description:

**Extract text fields and tables from PDF documents using Streamlit, PyMuPDF, and Tabula.**

## Future Improvements

- Add multi-page field extraction
- Improve field detection with more flexible patterns
- Export extracted results to CSV or Excel
- Add OCR for scanned PDFs that do not contain embedded text
- Improve document-type detection

## License

Add your preferred license before publishing if you want others to reuse the project.
