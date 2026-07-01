# agents/emergency_agent.py
"""
Emergency Alert Agent – scans the raw report for red‑flag terms and returns urgent alerts.
"""

from typing import Dict, Any
from utils.logger import get_logger
from llm.chains import emergency_chain

logger = get_logger("EmergencyAgent")

def emergency_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """Runs the emergency LLM chain on the raw report text.

    Detects critical conditions and returns a markdown alert block.
    """
    raw = state.get("raw_text", "")
    if not raw:
        logger.warning("Emergency Agent invoked with empty raw_text.")
        output = "⚠️ No report content provided for emergency detection."
    else:
        try:
            output = emergency_chain()(raw).strip()
            logger.info("Emergency detection completed.")
        except Exception as e:
            logger.error(f"Emergency chain failed: {e}")
            output = f"❌ Emergency detection failed: {e}"
    # Store output
    outputs = state.get("agent_outputs", {})
    outputs["emergency_agent"] = output
    state["agent_outputs"] = outputs

    # Mark completed
    completed = state.get("completed_agents", [])
    completed.append("emergency_agent")
    state["completed_agents"] = completed

    # Log for UI
    logs = state.get("logs", [])
    logs.append("🚨 Emergency alerts generated")
    state["logs"] = logs
    return state
