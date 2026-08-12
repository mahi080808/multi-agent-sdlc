"""Smoke tests for the orchestrator graph structure (no live API calls)."""
from src.orchestrator import build_graph


def test_graph_compiles():
    app = build_graph()
    assert app is not None


def test_graph_has_expected_nodes():
    app = build_graph()
    node_names = set(app.get_graph().nodes.keys())
    assert {"plan", "code", "test", "audit"}.issubset(node_names)
