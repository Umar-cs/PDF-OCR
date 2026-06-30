import streamlit as st
import fitz
import os
import tabula
import pandas as pd
import re

def extract_information_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    page = doc[0]
    words = page.get_text("words", sort=True)

    invoice_date = ""
    subtotal = ""
    tax = ""
    inv_number = ""
    balance_due = ""
    ibans = []

    for i, word in enumerate(words):
        text = word[4]
        if text == "DATE:":
            invoice_date = words[i + 1][4]
        elif text == "Subtotal":
            subtotal = words[i + 1][4]
        elif text == "Tax":
            tax = words[i + 1][4]
        elif text == "INVOICE":
            inv_number = words[i + 2][4]
        elif text == "BALANCE":
            balance_due = words[i + 2][4]

        # Extract IBAN-like patterns using regular expression
        iban_match = re.match(r'\b([A-Z]{2}\d{2}[ ]?\d{4}[ ]?\d{4}[ ]?\d{4}[ ]?\d{4}[ ]?\d{4}\b)', text)
        if iban_match:
            ibans.append(iban_match.group(0))

    return {
        "Invoice date": invoice_date,
        "Subtotal": subtotal,
        "Tax": tax,
        "Invoice number": inv_number,
        "Balance due": balance_due,
        "IBANs": ibans,
    }

def extract_tables_from_pdf(pdf_path):
    # Use tabula to extract tables
    tables = tabula.read_pdf(pdf_path, pages="all", multiple_tables=True)
    return tables

def main():
    st.title("PDF Information Extractor")
    
    uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

    if uploaded_file is not None:
        st.text("Extracting information from uploaded PDF...")

        # Save the uploaded file to a temporary location
        temp_path = f"temp_{uploaded_file.name}"
        with open(temp_path, "wb") as temp_file:
            temp_file.write(uploaded_file.getvalue())

        # Extract information from the PDF
        extracted_info = extract_information_from_pdf(temp_path)

        # Display extracted information
        st.header("Extracted Information:")
        st.write(extracted_info)

        # Extract tables from the PDF
        tables = extract_tables_from_pdf(temp_path)

        # Display tables
        st.header("Extracted Tables:")
        for i, table in enumerate(tables):
            st.subheader(f"Table {i + 1}")
            st.write(table)

        # Clean up: Delete the temporary file
        st.text("Cleaning up...")
        os.remove(temp_path)
        st.text("Cleanup complete.")

if __name__ == "__main__":
    main()
