# app.py
"""
MedGuardian AI – Streamlit Entry Point.
Premium dark glassmorphic UI with Outfit font. Orchestrates the full LangGraph
multi‑agent workflow and renders results in an interactive, professional layout.
"""

import os
import io
import time
import streamlit as st
from pathlib import Path
from dotenv import load_dotenv

# Load environment
load_dotenv()

# ─── Page Config (MUST be first Streamlit call) ───────────────────────────────
st.set_page_config(
    page_title="MedGuardian AI · Healthcare Navigator",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── LLM Backend Selection (Sidebar) ───────────────────────────────────────
with st.sidebar:
    st.header("LLM Backend")
    use_ollama = st.checkbox("Use Ollama (local)", value=False, help="Switch to Ollama local model")
    if use_ollama:
        os.environ["USE_OLLAMA"] = "true"
        ollama_url = st.text_input("Ollama URL", value="http://localhost:11434", help="Base URL for Ollama API")
        ollama_model = st.text_input("Model", value="gemma:2b", help="Ollama model name")
        os.environ["OLLAMA_URL"] = ollama_url
        os.environ["OLLAMA_MODEL"] = ollama_model
    else:
        os.environ["USE_OLLAMA"] = "false"

# ─── Global CSS ───────────────────────────────────────────────────────────────
st.markdown("""<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap" rel="stylesheet"/><style>
[data-testid="stSidebar"], [data-testid="collapsedControl"] {
    display: none !important;
}
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background: radial-gradient(ellipse at 20% 30%, #0d1f3c 0%, #050d1a 60%, #0a0f1e 100%);
    font-family: 'Outfit', sans-serif !important;
    color: #c9d1d9;
}
h1, h2, h3, h4, h5 { font-family: 'Outfit', sans-serif !important; }
.hero-wrap {
    background: linear-gradient(135deg, rgba(0,242,254,0.08) 0%, rgba(79,172,254,0.05) 100%);
    border: 1px solid rgba(0,242,254,0.18);
    border-radius: 20px;
    padding: 2.5rem 2rem 2rem 2rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.hero-wrap::before {
    content: "";
    position: absolute;
    top: -60px; right: -60px;
    width: 240px; height: 240px;
    background: radial-gradient(circle, rgba(0,242,254,0.12) 0%, transparent 70%);
    pointer-events: none;
}
.hero-title {
    font-size: 2.8rem;
    font-weight: 800;
    background: linear-gradient(90deg, #00f2fe, #4facfe, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0 0 0.3rem 0;
    line-height: 1.1;
}
.hero-sub {
    font-size: 1.05rem;
    color: #8b949e;
    margin: 0;
    font-weight: 400;
}
.hero-badge {
    display: inline-block;
    background: rgba(0,242,254,0.12);
    border: 1px solid rgba(0,242,254,0.3);
    color: #00f2fe;
    border-radius: 20px;
    padding: 0.2rem 0.8rem;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    margin-bottom: 0.8rem;
    text-transform: uppercase;
}
.glass-card {
    background: rgba(16, 24, 45, 0.7);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    backdrop-filter: blur(16px);
    padding: 1.5rem;
    margin-bottom: 1rem;
}
.agent-card {
    background: rgba(13, 20, 38, 0.8);
    border: 1px solid rgba(79,172,254,0.15);
    border-radius: 14px;
    padding: 1.2rem 1.5rem;
    margin-bottom: 0.8rem;
}
.badge-success { color: #00e676; font-weight: 600; }
.badge-warn    { color: #ff9100; font-weight: 600; }
.badge-error   { color: #ff3366; font-weight: 600; }
.badge-info    { color: #4facfe; font-weight: 600; }
.step-row {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 0.5rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.04);
    animation: fadeInUp 0.4s ease forwards;
}
.step-icon { font-size: 1.15rem; min-width: 1.5rem; }
.step-text { font-size: 0.9rem; color: #c9d1d9; }
.emergency-card {
    background: rgba(255, 51, 102, 0.08);
    border: 1px solid rgba(255, 51, 102, 0.4);
    border-left: 4px solid #ff3366;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    margin: 1rem 0;
}
.emergency-card h4 { color: #ff3366; margin: 0 0 0.5rem 0; }
.result-section {
    background: rgba(13, 20, 38, 0.85);
    border: 1px solid rgba(79,172,254,0.12);
    border-radius: 14px;
    padding: 1.5rem;
    margin-bottom: 1rem;
}
.result-section h3 {
    color: #4facfe;
    font-size: 1.1rem;
    font-weight: 600;
    margin: 0 0 0.8rem 0;
    border-bottom: 1px solid rgba(79,172,254,0.2);
    padding-bottom: 0.5rem;
}
.disclaimer {
    background: rgba(255,145,0,0.07);
    border: 1px solid rgba(255,145,0,0.2);
    border-radius: 10px;
    padding: 0.8rem 1.2rem;
    font-size: 0.8rem;
    color: #8b949e;
    margin-top: 1.5rem;
    line-height: 1.5;
}
.disclaimer strong { color: #ff9100; }
[data-testid="stTabs"] [role="tab"] {
    font-family: 'Outfit', sans-serif;
    font-weight: 500;
    color: #8b949e;
    padding: 0.5rem 1.2rem;
}
[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    color: #00f2fe;
    border-bottom: 2px solid #00f2fe;
}
.stDownloadButton button, .stButton button {
    background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%) !important;
    color: #050d1a !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 600 !important;
    padding: 0.45rem 1.2rem !important;
    transition: box-shadow 0.2s ease !important;
}
.stDownloadButton button:hover, .stButton button:hover {
    box-shadow: 0 0 20px rgba(0,242,254,0.4) !important;
}
[data-testid="stFileUploader"] {
    border: 2px dashed rgba(0,242,254,0.25) !important;
    border-radius: 14px !important;
    background: rgba(0,242,254,0.03) !important;
}
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes pulse-glow {
    0%, 100% { box-shadow: 0 0 0 0 rgba(0,242,254,0); }
    50%       { box-shadow: 0 0 20px 4px rgba(0,242,254,0.2); }
}
.pulse { animation: pulse-glow 2s ease infinite; }
</style>""", unsafe_allow_html=True)

# ─── Imports ──────────────────────────────────────────────────────────────────
from utils.helpers import initialize_directories
from utils.constants import (
    APP_NAME, APP_SUBTITLE, UPLOAD_DIR, REPORTS_DIR,
    ALLOWED_EXTENSIONS, MAX_FILE_SIZE_MB,
    AGENT_DISPLAY_NAMES, AGENT_FILES
)
from services.report_formatter import format_markdown_as_html, create_emergency_alert_box
from services.pdf_generator import build_report_pdf

initialize_directories()
UPLOAD_PATH = Path(UPLOAD_DIR)
REPORTS_PATH = Path(REPORTS_DIR)

# ─── Agent tab metadata ───────────────────────────────────────────────────────
AGENT_ICONS = {
    "ocr_agent":       "🔍",
    "supervisor_agent":"🧠",
    "medical_agent":   "🩺",
    "care_agent":      "💊",
    "doctor_agent":    "👨‍⚕️",
    "emergency_agent": "🚨",
    "summary_agent":   "📄",
}

# ─── Hero header ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
    <div class="hero-badge">🛡️ Multi‑Agent · Powered by Gemini</div>
    <h1 class="hero-title">MedGuardian AI</h1>
    <p class="hero-sub">AI-Powered Autonomous Healthcare Navigator — Upload your medical report and our specialized agents will extract, analyze, and guide you.</p>
</div>
""", unsafe_allow_html=True)

# ─── File Upload & Configuration (Main Page) ──────────────────────────────────
st.markdown("### 📤 Upload Medical Report")
uploaded_file = st.file_uploader(
    "Drop a PDF or medical image here",
    type=list(ALLOWED_EXTENSIONS),
    label_visibility="collapsed",
    help=f"Supported: PDF, PNG, JPG, JPEG · Max {MAX_FILE_SIZE_MB} MB"
)

# Configuration Options
col_opt1, col_opt2 = st.columns(2)
with col_opt1:
    show_raw = st.checkbox("Show raw markdown", value=False,
                           help="Display unformatted markdown text in each tab")
with col_opt2:
    auto_pdf = st.checkbox("Auto-save PDF to disk", value=True,
                           help=f"Save the PDF report to `{REPORTS_DIR}/`")

if uploaded_file:
    size_mb = uploaded_file.size / (1024 * 1024)
    if size_mb > MAX_FILE_SIZE_MB:
        st.error(f"File too large ({size_mb:.1f} MB). Limit is {MAX_FILE_SIZE_MB} MB.")
        st.stop()
    st.success(f"✅ Loaded: **{uploaded_file.name}** ({size_mb:.2f} MB)")

# ─── Agent overview cards (when no file is uploaded) ─────────────────────────
if not uploaded_file:
    st.markdown("### 🤖 Meet Your Agent Team")
    col1, col2, col3 = st.columns(3)
    agents_info = [
        ("🔍", "OCR Agent", "Extracts all text from PDFs and images using a 3-tier OCR pipeline."),
        ("🧠", "Supervisor Agent", "Classifies your report and intelligently delegates tasks to specialist agents."),
        ("🩺", "Medical Agent", "Explains medical terminology and flags abnormal values in plain English."),
        ("💊", "Care Agent", "Generates lifestyle, nutrition, and general care recommendations."),
        ("👨‍⚕️", "Doctor Agent", "Prepares a structured question guide (Symptoms · Tests · Follow-up)."),
        ("🚨", "Emergency Agent", "Scans for critical red-flag indicators and generates urgent alerts."),
    ]
    for i, (icon, name, desc) in enumerate(agents_info):
        col = [col1, col2, col3][i % 3]
        with col:
            st.markdown(f"""
            <div class="glass-card" style="min-height:130px;">
                <div style="font-size:1.8rem; margin-bottom:0.5rem;">{icon}</div>
                <div style="font-size:0.95rem; font-weight:600; color:#c9d1d9; margin-bottom:0.4rem;">{name}</div>
                <div style="font-size:0.8rem; color:#6e7681; line-height:1.5;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("""
    <div class="disclaimer">
        <strong>⚕️ Medical Disclaimer:</strong> MedGuardian AI is designed for educational
        purposes only. All outputs are generated by AI and do <em>not</em> constitute medical
        advice, diagnosis, or treatment. Always consult a licensed healthcare professional.
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ─── Save uploaded file ────────────────────────────────────────────────────────
file_path = UPLOAD_PATH / uploaded_file.name
with open(file_path, "wb") as f:
    f.write(uploaded_file.getbuffer())

# ─── Run pipeline ─────────────────────────────────────────────────────────────
st.markdown("---")
col_title, col_btn = st.columns([5, 1])
with col_title:
    st.markdown(f"### 🚀 Analyzing: **{uploaded_file.name}**")
with col_btn:
    run_btn = st.button("▶ Run Analysis", use_container_width=True)

# Execute on button click or auto-run if state not in session
if "final_state" not in st.session_state:
    run_btn = True  # auto-run on first upload

if run_btn:
    # Clear previous session results
    for k in ["final_state", "pdf_bytes", "pdf_saved_path"]:
        st.session_state.pop(k, None)

    # Progress container
    prog_box = st.container()
    with prog_box:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 🔄 Pipeline Progress")
        log_slot = st.empty()
        st.markdown("</div>", unsafe_allow_html=True)

    log_lines = []

    def render_logs(lines):
        html = "".join([
            f'<div class="step-row"><span class="step-icon">{l[:2]}</span>'
            f'<span class="step-text">{l[2:].strip()}</span></div>'
            for l in lines
        ])
        log_slot.markdown(f'<div style="max-height:280px;overflow-y:auto;">{html}</div>',
                          unsafe_allow_html=True)

    try:
        from mcp.client import MCPConnection
        from graph import graph as workflow_graph

        with MCPConnection() as _client:
            init_state = {
                "upload_path": str(file_path.resolve()),
                "logs": [],
                "agent_outputs": {},
                "completed_agents": [],
                "selected_agents": [],
            }

            # Stream execution and capture logs
            for chunk in workflow_graph.stream(init_state):
                for node_name, node_state in chunk.items():
                    new_logs = node_state.get("logs", [])
                    for msg in new_logs:
                        if msg not in log_lines:
                            log_lines.append(msg)
                    render_logs(log_lines)
                    final_state = node_state

            final_state = workflow_graph.invoke(init_state)
            log_lines = final_state.get("logs", log_lines)
            render_logs(log_lines)

        st.session_state["final_state"] = final_state

        # Generate PDF
        if auto_pdf:
            pdf_path = str(REPORTS_PATH / f"MedGuardian_Report_{uploaded_file.name.split('.')[0]}.pdf")
            build_report_pdf(final_state.get("agent_outputs", {}), pdf_path)
            st.session_state["pdf_saved_path"] = pdf_path

        # Also create in-memory PDF for download button
        pdf_path_tmp = str(REPORTS_PATH / "_tmp_download.pdf")
        build_report_pdf(final_state.get("agent_outputs", {}), pdf_path_tmp)
        with open(pdf_path_tmp, "rb") as pf:
            st.session_state["pdf_bytes"] = pf.read()

    except Exception as e:
        st.error(f"❌ Pipeline error: {e}")
        st.exception(e)
        st.stop()

# ─── Display results ──────────────────────────────────────────────────────────
if "final_state" not in st.session_state:
    st.stop()

final_state   = st.session_state["final_state"]
agent_outputs = final_state.get("agent_outputs", {})

if not agent_outputs:
    st.warning("⚠️ No agent outputs were generated. Check your API key and file.")
    st.stop()

# Collapsible detailed progress log on completion
with st.expander("⚙️ View Detailed Analysis Logs", expanded=False):
    render_logs(log_lines if 'log_lines' in locals() else final_state.get("logs", []))

st.success("✅ Analysis complete! Review your clinical navigator report below.")

# ── Emergency alert banner (shown at top if present) ──
emergency_text = agent_outputs.get("emergency_agent", "")
if emergency_text and "no urgent" not in emergency_text.lower() and "no critical" not in emergency_text.lower():
    st.markdown('<div class="emergency-card">', unsafe_allow_html=True)
    st.markdown("#### 🚨 Emergency Alerts Detected")
    st.markdown(format_markdown_as_html(emergency_text), unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ── Metric summary row ──
cols = st.columns(4)
metrics = [
    ("Agents Run",      len([a for a in final_state.get("completed_agents", []) if a not in ("ocr_agent", "supervisor_agent")]), "🤖"),
    ("Report Type",     final_state.get("report_type", "Unknown").replace("_"," ").title(), "📋"),
    ("Sections",        len([k for k in agent_outputs if k not in ("ocr_agent", "supervisor_agent")]), "📑"),
    ("Status",          "Complete", "✅"),
]
for col, (label, value, icon) in zip(cols, metrics):
    with col:
        st.markdown(f"""
        <div class="glass-card" style="text-align:center; padding:1rem;">
            <div style="font-size:1.6rem;">{icon}</div>
            <div style="font-size:1.4rem; font-weight:700; color:#00f2fe;">{value}</div>
            <div style="font-size:0.8rem; color:#8b949e;">{label}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# ── Tabbed output (Excluding technical OCR/Supervisor tabs from the main view) ──
tab_labels = []
tab_keys   = []

DISPLAY_ORDER = [
    "summary_agent", "medical_agent", "care_agent", "doctor_agent", "emergency_agent"
]

for key in DISPLAY_ORDER:
    if key in agent_outputs:
        icon = AGENT_ICONS.get(key, "📄")
        name = AGENT_DISPLAY_NAMES.get(key, key.replace("_"," ").title())
        tab_labels.append(f"{icon} {name}")
        tab_keys.append(key)

# Add any extra non-technical keys not in display order
for key in agent_outputs:
    if key not in tab_keys and key not in ("ocr_agent", "supervisor_agent"):
        icon = AGENT_ICONS.get(key, "📄")
        name = AGENT_DISPLAY_NAMES.get(key, key.replace("_"," ").title())
        tab_labels.append(f"{icon} {name}")
        tab_keys.append(key)

if tab_labels:
    tabs = st.tabs(tab_labels)
    for tab_obj, key in zip(tabs, tab_keys):
        with tab_obj:
            content = agent_outputs[key]
            if key == "emergency_agent":
                st.markdown('<div class="emergency-card">', unsafe_allow_html=True)
                st.markdown("#### 🚨 Emergency & Safety Alerts")
                st.markdown(format_markdown_as_html(content), unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.markdown('<div class="result-section">', unsafe_allow_html=True)
                icon = AGENT_ICONS.get(key, "📄")
                name = AGENT_DISPLAY_NAMES.get(key, key.replace("_"," ").title())
                st.markdown(f"<h3>{icon} {name}</h3>", unsafe_allow_html=True)
                if show_raw:
                    st.code(content, language="markdown")
                else:
                    st.markdown(format_markdown_as_html(content), unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

# ── Download section ──
st.markdown("---")
st.markdown("### 📥 Download Your Report")
dl_col1, dl_col2, dl_col3 = st.columns(3)

# Markdown download
summary_md = agent_outputs.get("summary_agent", "")
if summary_md:
    with dl_col1:
        st.download_button(
            label="⬇ Summary (Markdown)",
            data=summary_md,
            file_name=f"MedGuardian_Summary_{uploaded_file.name.split('.')[0]}.md",
            mime="text/markdown",
            use_container_width=True,
        )

# Full combined markdown
all_md = "\n\n---\n\n".join([
    f"# {AGENT_DISPLAY_NAMES.get(k, k)}\n\n{v}"
    for k, v in agent_outputs.items()
])
with dl_col2:
    st.download_button(
        label="⬇ Full Report (Markdown)",
        data=all_md,
        file_name=f"MedGuardian_FullReport_{uploaded_file.name.split('.')[0]}.md",
        mime="text/markdown",
        use_container_width=True,
    )

# PDF download
if "pdf_bytes" in st.session_state:
    with dl_col3:
        st.download_button(
            label="⬇ Full Report (PDF)",
            data=st.session_state["pdf_bytes"],
            file_name=f"MedGuardian_Report_{uploaded_file.name.split('.')[0]}.pdf",
            mime="application/pdf",
            use_container_width=True,
        )

if auto_pdf and "pdf_saved_path" in st.session_state:
    st.caption(f"✅ PDF also saved to: `{st.session_state['pdf_saved_path']}`")

# ── Raw Report Text Expander ──
ocr_text = agent_outputs.get("ocr_agent", "")
if ocr_text:
    with st.expander("🔍 View Raw Extracted Report Text", expanded=False):
        st.markdown(format_markdown_as_html(ocr_text), unsafe_allow_html=True)

# ── Disclaimer ──
st.markdown("""
<div class="disclaimer">
    <strong>⚕️ Medical Disclaimer:</strong> MedGuardian AI is an educational tool that uses
    artificial intelligence to help you understand your medical reports. All information
    provided is for informational purposes only and does <em>not</em> constitute medical advice,
    diagnosis, or treatment. Always consult a licensed and qualified healthcare professional
    before making any healthcare decisions.
</div>
""", unsafe_allow_html=True)
