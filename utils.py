"""
Utility functions for resume processing
"""

import os

def load_resume_text(file_path: str, format_type: str) -> str:
    """
    Load resume text from various file formats.

    Args:
        file_path: Path to the resume file
        format_type: File format (txt, pdf, docx)

    Returns:
        Extracted text from the file
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    if format_type == 'txt':
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    elif format_type == 'pdf':
        try:
            import PyPDF2
            text = ""
            with open(file_path, 'rb') as f:
                pdf_reader = PyPDF2.PdfReader(f)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
            return text
        except ImportError:
            raise ImportError("PyPDF2 is required for PDF support. Install with: pip install PyPDF2")
    elif format_type == 'docx':
        try:
            import docx
            doc = docx.Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except ImportError:
            raise ImportError("python-docx is required for DOCX support. Install with: pip install python-docx")
    else:
        raise ValueError(f"Unsupported format: {format_type}")

def detect_file_format(file_path: str) -> str:
    """
    Detect file format from file extension.

    Args:
        file_path: Path to the file

    Returns:
        Detected format (txt, pdf, docx)
    """
    extension = os.path.splitext(file_path)[1].lower()
    if extension == '.txt':
        return 'txt'
    elif extension == '.pdf':
        return 'pdf'
    elif extension == '.docx':
        return 'docx'
    else:
        # Default to txt for unknown extensions
        return 'txt'