# agents/summary_agent.py
"""
Summary Agent – aggregates outputs from all other agents into a final markdown report.
"""

from typing import Dict, Any
from utils.logger import get_logger
from llm.chains import summary_chain

logger = get_logger("SummaryAgent")

def summary_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """Generates the final summary using the LLM chain.

    It receives the accumulated `agent_outputs` dict, combines them into a prompt,
    and returns a comprehensive markdown report which will later be turned into PDF.
    """
    outputs = state.get("agent_outputs", {})
    if not outputs:
        logger.warning("Summary Agent invoked with no prior agent outputs.")
        output = "⚠️ No data available to generate a summary."
    else:
        try:
            # Pass the concatenated outputs to the LLM chain
            combined = "\n\n".join([f"## {key}\n{val}" for key, val in outputs.items()])
            output = summary_chain()(combined).strip()
            logger.info("Summary generation completed.")
        except Exception as e:
            logger.error(f"Summary chain failed: {e}")
            output = f"❌ Summary generation failed: {e}"
    # Store output
    outputs["summary_agent"] = output
    state["agent_outputs"] = outputs

    # Mark completed
    completed = state.get("completed_agents", [])
    completed.append("summary_agent")
    state["completed_agents"] = completed

    # Log for UI
    logs = state.get("logs", [])
    logs.append("📄 Final summary generated")
    state["logs"] = logs
    return state
