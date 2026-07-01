# graph/workflow.py
"""LangGraph StateGraph workflow for MedGuardian AI.

Flow:
  START
    → ocr_node
    → supervisor_node
    → [medical_node, care_node, doctor_node, emergency_node]  (all run sequentially)
    → summary_node
    → END
"""

from langgraph.graph import StateGraph, START, END
from .state import AgentState
from .nodes import (
    ocr_node_wrapper,
    supervisor_node_wrapper,
    medical_node_wrapper,
    care_node_wrapper,
    doctor_node_wrapper,
    emergency_node_wrapper,
    summary_node_wrapper,
)

# ─── Build the graph ──────────────────────────────────────────────────────────
builder = StateGraph(AgentState)

# Register nodes
builder.add_node("ocr_node",        ocr_node_wrapper)
builder.add_node("supervisor_node", supervisor_node_wrapper)
builder.add_node("medical_node",    medical_node_wrapper)
builder.add_node("care_node",       care_node_wrapper)
builder.add_node("doctor_node",     doctor_node_wrapper)
builder.add_node("emergency_node",  emergency_node_wrapper)
builder.add_node("summary_node",    summary_node_wrapper)

# Sequential edges (all agents always run for completeness)
builder.add_edge(START,             "ocr_node")
builder.add_edge("ocr_node",        "supervisor_node")
builder.add_edge("supervisor_node", "medical_node")
builder.add_edge("medical_node",    "care_node")
builder.add_edge("care_node",       "doctor_node")
builder.add_edge("doctor_node",     "emergency_node")
builder.add_edge("emergency_node",  "summary_node")
builder.add_edge("summary_node",    END)

# Compile the graph
graph = builder.compile()

__all__ = ["graph"]
