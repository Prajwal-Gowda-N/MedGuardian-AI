# graph/state.py
"""Typed state definition for the LangGraph workflow.

The state is a dictionary that is passed between nodes.  Using a TypedDict
helps static analysis and makes the expected keys explicit.
"""

from typing import TypedDict, List, Dict, Any

class AgentState(TypedDict, total=False):
    # Raw OCR output
    raw_text: str
    # Simple classification of the report (e.g. "blood_test")
    report_type: str
    # Ordered list of specialized agents that the Supervisor decided to run
    selected_agents: List[str]
    # Agents that have already completed their work
    completed_agents: List[str]
    # Mapping from agent name to its markdown output
    agent_outputs: Dict[str, str]
    # Paths of written markdown files (optional)
    file_paths: Dict[str, str]
    # Path to the final PDF report
    pdf_path: str
    # Log messages shown to the user in the UI
    logs: List[str]
    # Path of the uploaded file (used by the OCR node)
    upload_path: str
    # Any extra metadata you might need
    extra: Dict[str, Any]
