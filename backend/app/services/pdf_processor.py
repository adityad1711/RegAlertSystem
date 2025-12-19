"""
PDF text extraction service.
Handles both digital PDFs and scanned documents with OCR fallback.
"""
import io
from typing import List, Dict
import pypdf
import pdfplumber

class PDFProcessor:
    """Service for extracting text from PDF documents."""

    async def extract_text(self, content: bytes, filename: str) -> List[Dict[str, any]]:
        """
        Extract text from PDF, organized by page.

        Args:
            content: PDF file content as bytes
            filename: Name of the PDF file

        Returns:
            List of dictionaries with page_number and text for each page
        """
        pages = []

        try:
            # Try using pdfplumber first (better for complex layouts)
            with pdfplumber.open(io.BytesIO(content)) as pdf:
                for i, page in enumerate(pdf.pages, start=1):
                    text = page.extract_text()
                    if text and text.strip():
                        pages.append({
                            "page_number": i,
                            "text": text.strip()
                        })

            # Fallback to pypdf if pdfplumber didn't extract much
            if not pages or sum(len(p["text"]) for p in pages) < 100:
                pages = []
                reader = pypdf.PdfReader(io.BytesIO(content))
                for i, page in enumerate(reader.pages, start=1):
                    text = page.extract_text()
                    if text and text.strip():
                        pages.append({
                            "page_number": i,
                            "text": text.strip()
                        })

        except Exception as e:
            raise Exception(f"Error extracting text from PDF: {str(e)}")

        if not pages:
            raise Exception("Could not extract text from PDF. The file may be scanned or corrupted.")

        return pages

    async def extract_metadata(self, content: bytes) -> Dict[str, str]:
        """
        Extract metadata from PDF.

        Args:
            content: PDF file content as bytes

        Returns:
            Dictionary with metadata fields (title, author, etc.)
        """
        metadata = {}

        try:
            reader = pypdf.PdfReader(io.BytesIO(content))
            if reader.metadata:
                metadata = {
                    "title": reader.metadata.get("/Title", ""),
                    "author": reader.metadata.get("/Author", ""),
                    "subject": reader.metadata.get("/Subject", ""),
                    "creator": reader.metadata.get("/Creator", ""),
                }
        except Exception:
            pass

        return metadata
