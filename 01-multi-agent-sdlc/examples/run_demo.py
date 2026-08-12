"""CLI demo: run a feature request through the full agent pipeline."""
import argparse
from src.orchestrator import build_graph

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--request", required=True, help="Feature request in plain English")
    args = parser.parse_args()

    app = build_graph()
    final_state = app.invoke({"feature_request": args.request, "repo_context": ""})

    print("=== Spec ===")
    print(final_state["spec"])
    print("\n=== Diff ===")
    print(final_state["diff"])
    print("\n=== Test result ===")
    print(final_state["test_result"])
    print("\n=== Audit ===")
    print(final_state["audit_result"])
    print("\nNext step: a human reviews the above and opens the PR (see README).")
