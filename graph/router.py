# graph/router.py
"""Router for LangGraph workflow.
Defines conditional edges based on selected agents and completed agents.
"""

from typing import Dict, Any
from langgraph.graph import Edge, Conditional


def build_edges() -> list[Edge]:
    """Construct edges for the StateGraph.

    Workflow:
    1. OCR -> Supervisor
    2. Supervisor decides which agents to run, storing them in `state["selected_agents"]`.
    3. Conditional edges from Supervisor to each specialized agent if selected and not completed.
    4. After an agent finishes, loop back to Supervisor to check remaining agents.
    5. When all selected agents are completed, proceed to summary.
    """
    edges: list[Edge] = []
    # OCR to Supervisor
    edges.append(Edge(source="ocr_node", target="supervisor_node"))

    # List of possible specialized agents (node names)
    agents = ["medical_node", "care_node", "doctor_node", "emergency_node"]
    for agent in agents:
        # Conditional edge based on selection and completion status
        cond = Conditional(
            source="supervisor_node",
            target=agent,
            condition=lambda state, a=agent: (
                a.replace("_node", "") in state.get("selected_agents", [])
                and a.replace("_node", "") not in state.get("completed_agents", [])
            ),
        )
        edges.append(cond)

    # Loop back to supervisor after each specialized agent runs
    for agent in agents:
        edges.append(Edge(source=agent, target="supervisor_node"))

    # Final edge to summary when all selected agents are done
    def all_done(state: Dict[str, Any]) -> bool:
        selected = set(state.get("selected_agents", []))
        completed = set(state.get("completed_agents", []))
        return selected.issubset(completed)

    edges.append(Conditional(source="supervisor_node", target="summary_node", condition=all_done))
    return edges
