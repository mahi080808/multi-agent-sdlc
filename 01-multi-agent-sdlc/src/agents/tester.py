"""Test Writer agent: generates pytest tests for a diff and runs them in the sandbox."""
from anthropic import Anthropic
from src.config import ANTHROPIC_API_KEY, MODEL_NAME
from src.tools.sandbox_executor import SandboxExecutor

SYSTEM_PROMPT = """You are a QA engineer. Given a code diff, write pytest tests covering
the stated acceptance criteria, including edge cases. Return only the test file contents."""


class TesterAgent:
    def __init__(self, client: Anthropic | None = None, sandbox: SandboxExecutor | None = None):
        self.client = client or Anthropic(api_key=ANTHROPIC_API_KEY)
        self.sandbox = sandbox or SandboxExecutor()

    def write_and_run_tests(self, diff: str) -> dict:
        resp = self.client.messages.create(
            model=MODEL_NAME, max_tokens=2048,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": diff}],
        )
        test_code = resp.content[0].text
        result = self.sandbox.run_pytest(diff=diff, test_code=test_code)
        return {"test_code": test_code, "result": result}
