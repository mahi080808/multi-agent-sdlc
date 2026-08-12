"""Coder agent: implements a spec as a code diff, executed/validated in the sandbox."""
from anthropic import Anthropic
from src.config import ANTHROPIC_API_KEY, MODEL_NAME
from src.agents.product_manager import Spec

SYSTEM_PROMPT = """You are a senior software engineer. Implement the given spec as a
minimal, well-structured code diff (unified diff format). Only touch files necessary
to satisfy the acceptance criteria. Do not add tests -- that is a separate agent's job."""


class CoderAgent:
    def __init__(self, client: Anthropic | None = None):
        self.client = client or Anthropic(api_key=ANTHROPIC_API_KEY)

    def implement(self, spec: Spec, repo_context: str) -> str:
        prompt = (
            f"Spec:\n{spec.model_dump_json(indent=2)}\n\n"
            f"Relevant repo context:\n{repo_context}\n\nReturn only the diff."
        )
        resp = self.client.messages.create(
            model=MODEL_NAME, max_tokens=4096,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}],
        )
        return resp.content[0].text
