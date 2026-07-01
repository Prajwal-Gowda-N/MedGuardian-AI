# agents/care_agent.py
"""
Care Planning Agent – creates lifestyle, diet, medication schedule recommendations.
"""

from typing import Dict, Any
from utils.logger import get_logger
from llm.chains import care_chain

logger = get_logger("CareAgent")

def care_node(state: Dict[str, Any]) -> Dict[str, Any]:
    raw = state.get("raw_text", "")
    if not raw:
        logger.warning("Care Agent invoked with empty raw_text.")
        output = "⚠️ No report content provided for care planning."
    else:
        try:
            output = care_chain()(raw).strip()
            logger.info("Care planning completed.")
        except Exception as e:
            logger.error(f"Care chain failed: {e}")
            output = f"❌ Care planning failed: {e}"
    # Store
    outputs = state.get("agent_outputs", {})
    outputs["care_agent"] = output
    state["agent_outputs"] = outputs
    # Mark completed
    completed = state.get("completed_agents", [])
    completed.append("care_agent")
    state["completed_agents"] = completed
    # Log
    logs = state.get("logs", [])
    logs.append("🩺 Care plan generated")
    state["logs"] = logs
    return state
