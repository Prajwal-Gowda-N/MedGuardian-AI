import os
from pathlib import Path
from utils.logger import get_logger

logger = get_logger("PDFReaderService")

def extract_text_from_pdf(filepath: str, api_key: str = None) -> str:
    """
    Extracts text from a PDF file using a robust fallback chain:
    1. Try PyMuPDF (fitz)
    2. Fall back to pypdf (pure Python, unaffected by Windows DLL load blocks)
    3. Fall back to Gemini Multimodal parsing if local text extraction yields empty results (scanned PDFs)
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"PDF file not found at {filepath}")
        
    extracted_text = ""
    
    # Tier 1: Try PyMuPDF (fitz)
    try:
        logger.info("Attempting Tier 1 OCR: PyMuPDF (fitz)...")
        import fitz
        doc = fitz.open(filepath)
        for page in doc:
            extracted_text += page.get_text() + "\n"
        doc.close()
        extracted_text = extracted_text.strip()
        if len(extracted_text) > 100:
            logger.info("Tier 1 OCR (PyMuPDF) succeeded.")
            return extracted_text
    except Exception as e:
        logger.warning(f"Tier 1 OCR (PyMuPDF) failed or was blocked: {str(e)}")
        
    # Tier 2: Try pypdf (Pure Python)
    try:
        logger.info("Attempting Tier 2 OCR: pypdf (pure Python)...")
        import pypdf
        reader = pypdf.PdfReader(filepath)
        pypdf_text = ""
        for page in reader.pages:
            pypdf_text += (page.extract_text() or "") + "\n"
        pypdf_text = pypdf_text.strip()
        if len(pypdf_text) > 100:
            logger.info("Tier 2 OCR (pypdf) succeeded.")
            return pypdf_text
        else:
            extracted_text = pypdf_text  # Save for possible empty/short warning
    except Exception as e:
        logger.warning(f"Tier 2 OCR (pypdf) failed: {str(e)}")

    # Tier 3: Scanned PDF or Image-only PDF -> Use Gemini Vision OCR
    if api_key:
        try:
            logger.info("Attempting Tier 3 OCR: Gemini native document reading...")
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            
            # Read file bytes
            with open(filepath, "rb") as f:
                pdf_data = f.read()
                
            model = genai.GenerativeModel("gemini-2.5-flash")
            response = model.generate_content([
                {
                    "mime_type": "application/pdf",
                    "data": pdf_data
                },
                "Analyze this PDF document. Extract all of its text content verbatim. Do not summarize, format, edit, or omit any text. Transcribe everything exactly as written in the report."
            ])
            
            gemini_text = response.text.strip()
            if len(gemini_text) > 50:
                logger.info("Tier 3 OCR (Gemini document reading) succeeded.")
                return gemini_text
        except Exception as e:
            logger.error(f"Tier 3 OCR (Gemini document reading) failed: {str(e)}")
            
    # Return whatever we managed to extract or raise warning
    if extracted_text.strip():
        logger.warning("Returning partial/low-yield text extraction.")
        return extracted_text
        
    return "Error: Could not extract any text from the PDF report. The document might be fully encrypted, empty, or scanned without OCR capabilities."
