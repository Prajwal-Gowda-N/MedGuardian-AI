import os
import shutil
from pathlib import Path

def secure_path(base_dir: str, target_path: str) -> Path:
    """
    Validates and returns a secure, resolved path within base_dir.
    Raises ValueError if the path escapes base_dir (directory traversal protection).
    """
    base = Path(base_dir).resolve()
    target = Path(target_path)
    
    # Resolve path within base if it's relative
    if not target.is_absolute():
        target = base / target
        
    resolved_target = target.resolve()
    if not str(resolved_target).startswith(str(base)):
        raise ValueError("Security Violation: Path traversal detected outside allowed directory.")
    return resolved_target

def write_file(path: str, content: str, base_dir: str) -> str:
    """
    Writes content to a file. Creates directories if necessary.
    """
    try:
        resolved = secure_path(base_dir, path)
        resolved.parent.mkdir(parents=True, exist_ok=True)
        with open(resolved, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"Success: File successfully written to {path}"
    except Exception as e:
        return f"Error writing file: {str(e)}"

def read_file(path: str, base_dir: str) -> str:
    """
    Reads content from a file.
    """
    try:
        resolved = secure_path(base_dir, path)
        if not resolved.exists():
            return f"Error: File does not exist at {path}"
        with open(resolved, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

def delete_file(path: str, base_dir: str) -> str:
    """
    Deletes a file.
    """
    try:
        resolved = secure_path(base_dir, path)
        if not resolved.exists():
            return f"Error: File does not exist at {path}"
        if resolved.is_dir():
            shutil.rmtree(resolved)
            return f"Success: Directory successfully deleted at {path}"
        else:
            resolved.unlink()
            return f"Success: File successfully deleted at {path}"
    except Exception as e:
        return f"Error deleting file: {str(e)}"

def list_directory(path: str, base_dir: str) -> list:
    """
    Lists files in a directory.
    """
    try:
        resolved = secure_path(base_dir, path)
        if not resolved.exists():
            return [f"Error: Directory does not exist at {path}"]
        if not resolved.is_dir():
            return [f"Error: Path is a file, not a directory: {path}"]
        return [str(p.relative_to(resolved)) for p in resolved.iterdir()]
    except Exception as e:
        return [f"Error listing directory: {str(e)}"]
