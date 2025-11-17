import streamlit as st
import fitz
import pandas as pd
import re
from io import BytesIO

from regex_patterns import regex_patterns

patterns: dict = regex_patterns

def extract_field(text: str, field_patterns: list[str]) -> str:
    """
    Extract a field value from text using a list of regex patterns.
    
    Args:
        text (str): The text to search in.
        field_patterns (list[str]): A list of regex patterns to match against the text.
    
    Returns:
        str: The extracted value (first group from the matching pattern), or an empty string if no match found or value is "0".
    """
    for pattern in field_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            value = match.group(1).strip()
            return "" if value == "0" else value
    return ""

def clean_amount(amount_str: str) -> str:
    """
    Clean an amount string by removing commas and whitespace.
    
    Args:
        amount_str (str): The amount string to clean.
    
    Returns:
        str: The cleaned amount string with commas and spaces removed.
    """
    if amount_str:
        return re.sub(r'[,\s]', '', amount_str)
    return ""

def process_pdfs(files: list) -> list[dict]:
    """
    Process multiple PDF files and extract TDS challan data from them.
    
    Args:
        files (list): A list of uploaded file objects to process.
    
    Returns:
        list[dict]: A list of dictionaries containing extracted data, one per file. Each dictionary contains field values and file name.
    """
    results = []
    for file in files:
        try:
            text = ""
            with fitz.open(stream=file.read(), filetype="pdf") as doc:                
                for page in doc:
                    text += page.get_text()

            text = re.sub(r"\s+", " ", text).strip()
            extracted = {'File': file.name}

            for field, field_patterns in patterns.items():
                value = extract_field(text, field_patterns)
                if field in ["Amount", "Tax", "Surcharge", "Cess", "Interest", "Penalty", "Fee under 234E"]:
                    value = clean_amount(value)
                extracted[field] = value

            results.append(extracted)
        except Exception as e:
            st.error(f"Error processing {file.name}: {e}")
            error_row = {'File': file.name, 'Error': str(e)}
            results.append(error_row)
    return results

def setup_website() -> None:
    """Configure and display the Streamlit page layout and title section."""
    st.set_page_config(page_title="TDS Challan Extractor", page_icon="📄", layout="centered")

    # ======== Title Section ========
    st.title("📄 TDS Challan PDF Extractor")
    st.write("Easily extract data from multiple TDS Challan PDFs and download the result as Excel.")

def extractor():
    """Handle the main extraction workflow including file upload, processing, and data export."""
    # ======== File Upload ========
    uploaded_files = st.file_uploader("Upload one or more TDS Challan PDF files", type=["pdf"], accept_multiple_files=True)

    # ======== Process Button ========
    if st.button("🔍 Extract Data"):
        if not uploaded_files:
            st.warning("Please upload at least one PDF file.")
        else:
            with st.spinner("Processing PDFs... Please wait..."):
                results = process_pdfs(uploaded_files)
                if results:
                    df = pd.DataFrame(results)
                    st.success("✅ Extraction complete!")

                    st.dataframe(df)

                    output = BytesIO()
                    df.to_excel(output, index=False)
                    st.download_button(
                        label="📥 Download Excel File",
                        data=output.getvalue(),
                        file_name="TDS_Challan_Extracted_Data.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
                else:
                    st.error("No data extracted from the uploaded files.")

def developer_credits() -> None:
    """Display developer credits and information section."""
    # ======== Creator Section ========
    st.markdown("---")
    st.subheader("👨‍💻 Creator")
    
    with open('developer_credits.md', 'r') as file:
        md_content = file.read()   
    st.markdown(md_content)

def main() -> None:
    setup_website()
    extractor()
    developer_credits()

if __name__=='__main__':
    main()