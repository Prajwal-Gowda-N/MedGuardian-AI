# graph/nodes.py
"""LangGraph node wrappers.

Each function receives the shared ``AgentState`` dictionary, calls the
corresponding agent implementation, and returns the updated state.
"""

from typing import Dict, Any

from agents import (
    ocr_node,
    supervisor_node,
    medical_node,
    care_node,
    doctor_node,
    emergency_node,
    summary_node,
)

# The node signatures required by LangGraph are ``(state) -> (state)``
# (they may also be async, but we keep them sync for simplicity).

def ocr_node_wrapper(state: Dict[str, Any]) -> Dict[str, Any]:
    """Wrapper for the OCR agent.

    Expected ``state`` keys:
        - upload_path: absolute path to the user‑uploaded file.
    """
    upload_path = state.get("upload_path")
    if not upload_path:
        raise ValueError("upload_path not set in state before OCR step.")
    return ocr_node(state, upload_path)


def supervisor_node_wrapper(state: Dict[str, Any]) -> Dict[str, Any]:
    """Wrapper for the Supervisor agent – decides which agents to run."""
    return supervisor_node(state)


def medical_node_wrapper(state: Dict[str, Any]) -> Dict[str, Any]:
    return medical_node(state)


def care_node_wrapper(state: Dict[str, Any]) -> Dict[str, Any]:
    return care_node(state)


def doctor_node_wrapper(state: Dict[str, Any]) -> Dict[str, Any]:
    return doctor_node(state)


def emergency_node_wrapper(state: Dict[str, Any]) -> Dict[str, Any]:
    return emergency_node(state)


def summary_node_wrapper(state: Dict[str, Any]) -> Dict[str, Any]:
    return summary_node(state)
