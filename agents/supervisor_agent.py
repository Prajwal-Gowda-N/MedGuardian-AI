# agents/supervisor_agent.py
"""
Supervisor Agent – classifies the report type and selects which specialist
agents should run next.

Decision logic:
- Always runs: medical_agent
- If report contains drug/medication-related language: care_agent
- If report mentions "doctor", "appointment", "follow-up": doctor_agent
- If report contains critical/urgent values: emergency_agent
"""

from typing import Dict, Any, List
from utils.logger import get_logger

logger = get_logger("SupervisorAgent")

# Keywords that trigger each optional agent
_CARE_KEYWORDS = [
    "medication", "prescription", "dosage", "diet", "lifestyle", "exercise",
    "chronic", "blood pressure", "glucose", "cholesterol",
]
_DOCTOR_KEYWORDS = [
    "doctor", "physician", "appointment", "follow-up", "consult",
    "specialist", "referral", "next visit",
]
_EMERGENCY_KEYWORDS = [
    "critical", "urgent", "emergency", "severe", "immediately",
    "danger", "life-threatening", "abnormal", "high risk",
    "troponin", "infarction", "sepsis", "stroke",
]


def supervisor_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """Classifies the report and selects specialist agents.

    Populates:
        state["report_type"]: e.g. "blood_test", "radiology", "general"
        state["selected_agents"]: list of agent keys to run
    """
    raw = state.get("raw_text", "").lower()
    selected: List[str] = ["medical_agent"]  # always run medical

    # Classify report type from keywords
    if any(w in raw for w in ["x-ray", "mri", "ct scan", "ultrasound", "radiology", "imaging"]):
        report_type = "radiology"
    elif any(w in raw for w in ["haemoglobin", "hemoglobin", "platelet", "wbc", "rbc", "complete blood"]):
        report_type = "blood_test"
    elif any(w in raw for w in ["ecg", "ekg", "electrocardiogram", "cardiac", "heart rate"]):
        report_type = "cardiac"
    elif any(w in raw for w in ["glucose", "insulin", "hba1c", "diabetes"]):
        report_type = "diabetes"
    else:
        report_type = "general"

    # Select optional agents
    if any(kw in raw for kw in _CARE_KEYWORDS):
        selected.append("care_agent")
    if any(kw in raw for kw in _DOCTOR_KEYWORDS):
        selected.append("doctor_agent")
    if any(kw in raw for kw in _EMERGENCY_KEYWORDS):
        selected.append("emergency_agent")

    # Always include doctor_agent and care_agent for a complete analysis
    if "care_agent" not in selected:
        selected.append("care_agent")
    if "doctor_agent" not in selected:
        selected.append("doctor_agent")
    if "emergency_agent" not in selected:
        selected.append("emergency_agent")

    # Summary agent always runs last
    if "summary_agent" not in selected:
        selected.append("summary_agent")

    logger.info(f"Supervisor: report_type={report_type}, agents={selected}")

    state["report_type"] = report_type
    state["selected_agents"] = selected

    # Store as output for display
    outputs = state.get("agent_outputs", {})
    outputs["supervisor_agent"] = (
        f"**Report Type:** {report_type.replace('_',' ').title()}\n\n"
        f"**Agents Selected:** {', '.join(selected)}\n\n"
        f"*The Supervisor AI has reviewed the report and intelligently delegated tasks to the appropriate specialist agents.*"
    )
    state["agent_outputs"] = outputs

    completed = state.get("completed_agents", [])
    completed.append("supervisor_agent")
    state["completed_agents"] = completed

    logs = state.get("logs", [])
    logs.append(f"🧠 Supervisor classified report as: **{report_type}** — routing to {len(selected)} agents")
    state["logs"] = logs
    return state
