"""
PDF Helper Module
Extracts text from PDF resumes
"""

import PyPDF2
from typing import Optional

def extract_text_from_pdf(pdf_file) -> str:
    """
    Extract text content from PDF file
    
    Args:
        pdf_file: Gradio file upload object
        
    Returns:
        Extracted text or error message
    """
    try:
        # Open the PDF file
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        
        # Extract text from all pages
        text = ""
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            text += page.extract_text() + "\n"
        
        if not text.strip():
            return "❌ Could not extract text from PDF. It might be an image-based PDF."
        
        return text.strip()
        
    except Exception as e:
        return f"❌ Error reading PDF: {str(e)}"


def extract_text_from_file(file_path: str) -> str:
    """
    Extract text from various file types
    
    Args:
        file_path: Path to uploaded file
        
    Returns:
        Extracted text
    """
    try:
        if file_path.lower().endswith('.pdf'):
            return extract_text_from_pdf(file_path)
        elif file_path.lower().endswith('.txt'):
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        else:
            return "❌ Unsupported file format. Please upload PDF or TXT file."
    except Exception as e:
        return f"❌ Error: {str(e)}"