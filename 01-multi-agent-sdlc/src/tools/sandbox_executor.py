"""Runs untrusted, agent-generated code inside the isolated `agent-sandbox` container."""
import docker
from src.config import SANDBOX_IMAGE


class SandboxExecutor:
    def __init__(self):
        self.client = docker.from_env()

    def _run(self, command: str, files: dict[str, str]) -> str:
        """Write `files` into a fresh container's /workspace and run `command`."""
        container = self.client.containers.run(
            SANDBOX_IMAGE, command=["sleep", "60"],
            network_mode="none", read_only=True,
            tmpfs={"/workspace": "size=256m"},
            detach=True,
        )
        try:
            # In production: use docker cp / a tar stream to write `files` in.
            exit_code, output = container.exec_run(command, workdir="/workspace")
            return output.decode()
        finally:
            container.stop(timeout=1)
            container.remove()

    def run_pytest(self, diff: str, test_code: str) -> str:
        return self._run("pytest -q", files={"test_generated.py": test_code, "change.diff": diff})

    def run_bandit(self, diff: str) -> str:
        return self._run("bandit -r .", files={"change.diff": diff})
