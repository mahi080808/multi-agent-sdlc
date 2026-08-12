"""LangGraph state machine wiring PM -> Coder -> Tester -> Auditor -> human gate."""
from typing import TypedDict
from langgraph.graph import StateGraph, END

from src.agents.product_manager import ProductManagerAgent
from src.agents.coder import CoderAgent
from src.agents.tester import TesterAgent
from src.agents.security_auditor import SecurityAuditorAgent


class SDLCState(TypedDict, total=False):
    feature_request: str
    repo_context: str
    spec: dict
    diff: str
    test_result: dict
    audit_result: dict
    approved: bool


def build_graph() -> StateGraph:
    pm, coder, tester, auditor = (
        ProductManagerAgent(), CoderAgent(), TesterAgent(), SecurityAuditorAgent()
    )

    def plan(state: SDLCState) -> SDLCState:
        spec = pm.draft_spec(state["feature_request"])
        return {"spec": spec.model_dump()}

    def code(state: SDLCState) -> SDLCState:
        from src.agents.product_manager import Spec
        diff = coder.implement(Spec(**state["spec"]), state.get("repo_context", ""))
        return {"diff": diff}

    def test(state: SDLCState) -> SDLCState:
        return {"test_result": tester.write_and_run_tests(state["diff"])}

    def audit(state: SDLCState) -> SDLCState:
        return {"audit_result": auditor.audit(state["diff"])}

    graph = StateGraph(SDLCState)
    graph.add_node("plan", plan)
    graph.add_node("code", code)
    graph.add_node("test", test)
    graph.add_node("audit", audit)
    graph.set_entry_point("plan")
    graph.add_edge("plan", "code")
    graph.add_edge("code", "test")
    graph.add_edge("test", "audit")
    graph.add_edge("audit", END)  # human approval gate happens outside the graph
    return graph.compile()
