import os

# Application Information
APP_NAME = "MedGuardian AI"
APP_SUBTITLE = "AI-Powered Multi-Agent Healthcare Navigator"

# Directory paths
UPLOAD_DIR = "uploads"
REPORTS_DIR = "generated_reports"
SAMPLES_DIR = "sample_reports"

# Allowed file specifications
ALLOWED_EXTENSIONS = {"pdf", "png", "jpg", "jpeg"}
MAX_FILE_SIZE_MB = 10  # 10 MB limit
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024

# Agent Names and Keys
AGENT_SUPERVISOR = "supervisor_agent"
AGENT_OCR = "ocr_agent"
AGENT_MEDICAL = "medical_agent"
AGENT_CARE = "care_agent"
AGENT_DOCTOR = "doctor_agent"
AGENT_EMERGENCY = "emergency_agent"
AGENT_SUMMARY = "summary_agent"

# Mapping of Agent Keys to Display Names
AGENT_DISPLAY_NAMES = {
    AGENT_SUPERVISOR: "Orchestration Plan",
    AGENT_OCR: "Extracted Text",
    AGENT_MEDICAL: "Medical Explanation",
    AGENT_CARE: "Wellness & Care Plan",
    AGENT_DOCTOR: "Doctor Discussion Guide",
    AGENT_EMERGENCY: "Urgent Alerts",
    AGENT_SUMMARY: "Executive Summary"
}

# Mapping of Agent Keys to Output Markdown files
AGENT_FILES = {
    AGENT_MEDICAL: "medical_explanation.md",
    AGENT_CARE: "care_plan.md",
    AGENT_DOCTOR: "doctor_questions.md",
    AGENT_EMERGENCY: "emergency_alert.md",
    AGENT_SUMMARY: "summary.md"
}

# Theme Colors (Premium Medical Tech Aesthetic)
COLOR_BG_DARK = "#0d1117"
COLOR_BG_CARD = "rgba(22, 33, 54, 0.6)"
COLOR_ACCENT_TEAL = "#00f2fe"
COLOR_ACCENT_BLUE = "#4facfe"
COLOR_ACCENT_GREEN = "#00e676"
COLOR_ACCENT_RED = "#ff3366"
COLOR_ACCENT_ORANGE = "#ff9100"
COLOR_TEXT_MUTED = "#8b949e"
COLOR_TEXT_LIGHT = "#c9d1d9"
