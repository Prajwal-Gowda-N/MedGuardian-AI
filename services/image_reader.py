import os
from PIL import Image
from pathlib import Path
from utils.logger import get_logger

logger = get_logger("ImageReaderService")

def extract_text_from_image(filepath: str, api_key: str = None) -> str:
    """
    Extracts text from an image using a robust fallback chain:
    1. Try pytesseract (Tesseract OCR)
    2. Fall back to Gemini Multimodal vision API
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Image file not found at {filepath}")
        
    # Open image
    try:
        image = Image.open(filepath)
    except Exception as e:
        raise ValueError(f"Could not open image file: {str(e)}")
        
    # Tier 1: Try pytesseract
    try:
        logger.info("Attempting Tier 1 OCR: pytesseract...")
        import pytesseract
        # If tesseract is installed in standard Windows location, we try to set it dynamically
        tess_dirs = [
            r"C:\Program Files\Tesseract-OCR\tesseract.exe",
            r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"
        ]
        for td in tess_dirs:
            if os.path.exists(td):
                pytesseract.pytesseract.tesseract_cmd = td
                break
                
        text = pytesseract.image_to_string(image)
        text = text.strip()
        if len(text) > 50:
            logger.info("Tier 1 OCR (pytesseract) succeeded.")
            return text
    except Exception as e:
        logger.warning(f"Tier 1 OCR (pytesseract) failed or not configured: {str(e)}")
        
    # Tier 2: Try Gemini Multimodal Vision API
    if api_key:
        try:
            logger.info("Attempting Tier 2 OCR: Gemini Multimodal Vision...")
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            
            model = genai.GenerativeModel("gemini-2.5-flash")
            response = model.generate_content([
                image,
                "Analyze this image containing a medical report. Extract all of its text content verbatim. Do not summarize, format, edit, or omit any text. Transcribe everything exactly as written in the report."
            ])
            
            gemini_text = response.text.strip()
            if len(gemini_text) > 10:
                logger.info("Tier 2 OCR (Gemini Vision) succeeded.")
                return gemini_text
        except Exception as e:
            logger.error(f"Tier 2 OCR (Gemini Vision) failed: {str(e)}")
            
    return "Error: Could not extract any text from the medical report image. Make sure the image is clear and contains readable text, or check your API key configurations."
