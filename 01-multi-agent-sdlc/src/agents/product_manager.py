"""Product Manager agent: turns a free-text feature request into a structured spec."""
from pydantic import BaseModel
from anthropic import Anthropic
from src.config import ANTHROPIC_API_KEY, MODEL_NAME

SYSTEM_PROMPT = """You are a senior product manager. Given a feature request, produce a
structured spec with: a one-paragraph problem statement, a numbered list of acceptance
criteria (testable, unambiguous), and any explicit non-goals. Respond as JSON with keys:
problem_statement, acceptance_criteria (list[str]), non_goals (list[str])."""


class Spec(BaseModel):
    problem_statement: str
    acceptance_criteria: list[str]
    non_goals: list[str] = []


class ProductManagerAgent:
    def __init__(self, client: Anthropic | None = None):
        self.client = client or Anthropic(api_key=ANTHROPIC_API_KEY)

    def draft_spec(self, feature_request: str) -> Spec:
        resp = self.client.messages.create(
            model=MODEL_NAME,
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": feature_request}],
        )
        # NOTE: add robust JSON extraction/retry logic before production use.
        import json
        text = resp.content[0].text
        return Spec(**json.loads(text))
