# services/report_formatter.py
"""
Report formatting utilities for the MedGuardian AI Streamlit UI.
Converts markdown text to styled HTML for display.
"""

import re


def format_markdown_as_html(md_text: str) -> str:
    """
    Converts Markdown to styled HTML for Streamlit display.
    Uses the `markdown` library if available, otherwise falls back to regex.
    """
    if not md_text:
        return ""

    try:
        import markdown as md_lib
        html = md_lib.markdown(md_text, extensions=["extra", "tables", "nl2br"])
    except ImportError:
        # Regex fallback
        html = md_text
        html = re.sub(r'^### (.*?)$', r'<h5 style="color:#a78bfa;">\1</h5>', html, flags=re.MULTILINE)
        html = re.sub(r'^## (.*?)$',  r'<h4 style="color:#4facfe;">\1</h4>', html, flags=re.MULTILINE)
        html = re.sub(r'^# (.*?)$',   r'<h3 style="color:#00f2fe;">\1</h3>', html, flags=re.MULTILINE)
        html = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', html)
        html = re.sub(r'\*(.*?)\*',     r'<i>\1</i>', html)
        html = re.sub(r'^- (.*?)$',     r'<li>\1</li>', html, flags=re.MULTILINE)
        html = html.replace('\n\n', '<br><br>')

    # Wrap in a styled container
    return f"""
    <div style="
        font-family:'Outfit',sans-serif;
        color:#c9d1d9;
        line-height:1.75;
        font-size:0.95rem;
    ">{html}</div>
    """


def create_emergency_alert_box(alert_text: str) -> str:
    """
    Wraps alert text in a high-visibility HTML card for Streamlit.
    """
    return f"""
    <div style="
        background: rgba(255,51,102,0.08);
        border: 1px solid rgba(255,51,102,0.4);
        border-left: 4px solid #ff3366;
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        margin: 1rem 0;
    ">
        <h4 style="color:#ff3366; margin:0 0 0.5rem 0;">⚠️ URGENT CLINICAL NOTICE</h4>
        <div style="color:#c9d1d9; font-size:0.9rem; line-height:1.6;">
            {format_markdown_as_html(alert_text)}
        </div>
    </div>
    """
