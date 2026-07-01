import os
import shutil
from pathlib import Path
from utils.constants import UPLOAD_DIR, REPORTS_DIR
from utils.logger import get_logger

logger = get_logger("FileManagerService")

def save_uploaded_file(uploaded_file, destination_dir: str = UPLOAD_DIR) -> str:
    """
    Saves an uploaded file buffer to a directory.
    Returns the absolute path to the saved file.
    """
    os.makedirs(destination_dir, exist_ok=True)
    filename = Path(uploaded_file.name).name  # Prevent directory traversal in filename
    filepath = Path(destination_dir) / filename
    
    with open(filepath, "wb") as f:
        f.write(uploaded_file.getbuffer())
        
    logger.info(f"Saved uploaded file to {filepath}")
    return str(filepath.resolve())

def delete_file(filepath: str):
    """Deletes a single file from disk."""
    try:
        path = Path(filepath)
        if path.exists():
            path.unlink()
            logger.info(f"Deleted file {filepath}")
    except Exception as e:
        logger.error(f"Error deleting file {filepath}: {str(e)}")

def cleanup_session_files(upload_path: str = None, report_paths: list[str] = None):
    """
    Cleans up uploaded and generated files associated with a run.
    """
    if upload_path:
        delete_file(upload_path)
        
    if report_paths:
        for path in report_paths:
            delete_file(path)

def clear_directory(directory_path: str):
    """Cleans up all files in a directory."""
    try:
        path = Path(directory_path)
        if path.exists() and path.is_dir():
            for item in path.iterdir():
                if item.is_file():
                    item.unlink()
                elif item.is_dir():
                    shutil.rmtree(item)
            logger.info(f"Cleared directory {directory_path}")
    except Exception as e:
        logger.error(f"Error clearing directory {directory_path}: {str(e)}")
