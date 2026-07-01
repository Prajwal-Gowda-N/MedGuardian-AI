# agents/doctor_agent.py
"""
Doctor Assistant Agent – provides a concise list of questions and next‑step recommendations for the physician.
"""

from typing import Dict, Any
from utils.logger import get_logger
from llm.chains import doctor_chain

logger = get_logger("DoctorAgent")

def doctor_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """Runs the doctor‑assistant LLM chain on the raw report text.

    The output is a markdown list of prepared questions, follow‑up tests, and key points
    for the doctor to discuss with the patient.
    """
    raw = state.get("raw_text", "")
    if not raw:
        logger.warning("Doctor Agent invoked with empty raw_text.")
        output = "⚠️ No report content provided for doctor assistance."
    else:
        try:
            output = doctor_chain()(raw).strip()
            logger.info("Doctor assistance content generated.")
        except Exception as e:
            logger.error(f"Doctor chain failed: {e}")
            output = f"❌ Doctor assistance failed: {e}"
    # Store output
    outputs = state.get("agent_outputs", {})
    outputs["doctor_agent"] = output
    state["agent_outputs"] = outputs

    # Mark completed
    completed = state.get("completed_agents", [])
    completed.append("doctor_agent")
    state["completed_agents"] = completed

    # Log for UI
    logs = state.get("logs", [])
    logs.append("🩺 Doctor assistance generated")
    state["logs"] = logs
    return state
