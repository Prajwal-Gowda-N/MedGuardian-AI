# agents/ocr_agent.py
"""
OCR Agent – reads the uploaded file (PDF or image) and extracts raw text.
Uses the 3-tier extraction pipeline defined in `services.pdf_reader` and
`services.image_reader`.
"""

from typing import Dict, Any
from pathlib import Path
from utils.logger import get_logger

logger = get_logger("OCRAgent")


def ocr_node(state: Dict[str, Any], upload_path: str = None) -> Dict[str, Any]:
    """Extracts raw text from the uploaded medical report file.

    Supports: PDF (tier 1 PyMuPDF → tier 2 pypdf → tier 3 Gemini Vision),
    and image files (pytesseract → Gemini Vision fallback).
    """
    path = upload_path or state.get("upload_path", "")
    if not path:
        logger.error("OCR Agent: no upload_path provided.")
        state["raw_text"] = "❌ No file path provided to OCR agent."
        return state

    ext = Path(path).suffix.lower()
    logger.info(f"OCR Agent processing: {path} (ext={ext})")

    raw_text = ""
    try:
        if ext == ".pdf":
            from services.pdf_reader import extract_text_from_pdf
            import os
            api_key = os.environ.get("GOOGLE_API_KEY")
            raw_text = extract_text_from_pdf(path, api_key=api_key)
        elif ext in (".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".webp"):
            from services.image_reader import extract_text_from_image
            import os
            api_key = os.environ.get("GOOGLE_API_KEY")
            raw_text = extract_text_from_image(path, api_key=api_key)
        else:
            raw_text = f"❌ Unsupported file type: {ext}"

        logger.info(f"OCR Agent extracted {len(raw_text)} characters.")
    except Exception as e:
        logger.error(f"OCR Agent failed: {e}")
        raw_text = f"❌ OCR extraction failed: {e}"

    # Store in state
    state["raw_text"] = raw_text

    # Store as agent output too so it appears in the UI
    outputs = state.get("agent_outputs", {})
    outputs["ocr_agent"] = f"**Extracted {len(raw_text)} characters from the report.**\n\n```\n{raw_text[:2000]}{'...' if len(raw_text) > 2000 else ''}\n```"
    state["agent_outputs"] = outputs

    completed = state.get("completed_agents", [])
    completed.append("ocr_agent")
    state["completed_agents"] = completed

    logs = state.get("logs", [])
    logs.append(f"🔍 OCR complete — {len(raw_text):,} characters extracted")
    state["logs"] = logs
    return state
