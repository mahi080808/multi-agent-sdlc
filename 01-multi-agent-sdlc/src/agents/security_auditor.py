"""Security Auditor agent: runs static analysis + an LLM review pass over a diff."""
from anthropic import Anthropic
from src.config import ANTHROPIC_API_KEY, MODEL_NAME
from src.tools.sandbox_executor import SandboxExecutor

SYSTEM_PROMPT = """You are an application security reviewer. Given a code diff and a
Bandit static-analysis report, list any security concerns (injection, auth, secrets,
unsafe deserialization, etc.) with severity (low/med/high). If none, say so explicitly."""


class SecurityAuditorAgent:
    def __init__(self, client: Anthropic | None = None, sandbox: SandboxExecutor | None = None):
        self.client = client or Anthropic(api_key=ANTHROPIC_API_KEY)
        self.sandbox = sandbox or SandboxExecutor()

    def audit(self, diff: str) -> dict:
        bandit_report = self.sandbox.run_bandit(diff=diff)
        resp = self.client.messages.create(
            model=MODEL_NAME, max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": f"Diff:\n{diff}\n\nBandit report:\n{bandit_report}"}],
        )
        return {"bandit_report": bandit_report, "llm_review": resp.content[0].text}
