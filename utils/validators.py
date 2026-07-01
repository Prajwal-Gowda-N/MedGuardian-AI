import os
from utils.constants import ALLOWED_EXTENSIONS, MAX_FILE_SIZE_BYTES

def validate_uploaded_file(file_name: str, file_size: int) -> tuple[bool, str]:
    """
    Validates the uploaded file name and size.
    Returns (is_valid, error_message).
    """
    # Extension Check
    if "." not in file_name:
        return False, "File does not have an extension."
        
    ext = file_name.rsplit(".", 1)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        return False, f"Unsupported file type. Allowed formats: {', '.join(ALLOWED_EXTENSIONS).upper()}"
        
    # Size Check
    if file_size > MAX_FILE_SIZE_BYTES:
        max_mb = MAX_FILE_SIZE_BYTES / (1024 * 1024)
        return False, f"File size exceeds the limit of {max_mb:.1f} MB."
        
    return True, ""
