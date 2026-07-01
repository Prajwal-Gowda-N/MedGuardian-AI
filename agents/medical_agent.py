# agents/medical_agent.py
"""
Medical Analysis Agent – explains medical terminology, flags abnormal values,
and provides a plain‑English summary of the report.
"""

from typing import Dict, Any
from utils.logger import get_logger
from llm.chains import medical_chain

logger = get_logger("MedicalAgent")

def medical_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """Runs the medical LLM chain on the extracted raw text.

    Updates `agent_outputs['medical_agent']` with the Markdown result and logs.
    """
    raw = state.get("raw_text", "")
    logger.info("Medical Agent processing report.")
    try:
        output = medical_chain()(raw)
    except Exception as e:
        logger.error(f"Medical chain failed: {e}")
        output = "Error: Medical analysis could not be performed."

    # Store output
    outputs = state.get("agent_outputs", {})
    outputs["medical_agent"] = output
    state["agent_outputs"] = outputs
    # Mark as completed
    completed = state.get("completed_agents", [])
    completed.append("medical_agent")
    state["completed_agents"] = completed
    # Log
    logs = state.get("logs", [])
    logs.append("🩺 Medical analysis completed")
    state["logs"] = logs
    return state
