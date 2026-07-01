import os
from pathlib import Path
from utils.constants import UPLOAD_DIR, REPORTS_DIR, SAMPLES_DIR

def initialize_directories():
    """Ensures all required operational directories exist."""
    dirs = [UPLOAD_DIR, REPORTS_DIR, SAMPLES_DIR]
    for d in dirs:
        os.makedirs(d, exist_ok=True)
        # Create a placeholder in sample_reports if empty
        if d == SAMPLES_DIR:
            placeholder = Path(d) / "placeholder.txt"
            if not placeholder.exists():
                with open(placeholder, "w") as f:
                    f.write("Sample reports directory placeholder.")

def clean_markdown_fences(text: str) -> str:
    """Cleans markdown code block boundaries (like ```markdown ... ```) if returned by LLM."""
    lines = text.split("\n")
    if lines and (lines[0].strip().startswith("```markdown") or lines[0].strip().startswith("```html") or lines[0].strip().startswith("```")):
        lines = lines[1:]
    if lines and lines[-1].strip().startswith("```"):
        lines = lines[:-1]
    return "\n".join(lines).strip()
