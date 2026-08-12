"""Central configuration loaded from environment variables."""
import os
from dotenv import load_dotenv

load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_REPO = os.getenv("GITHUB_REPO")
SANDBOX_IMAGE = os.getenv("SANDBOX_IMAGE", "agent-sandbox:latest")
MODEL_NAME = os.getenv("AGENT_MODEL", "claude-sonnet-5")
