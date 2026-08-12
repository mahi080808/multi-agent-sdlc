# Autonomous Multi-Agent Software Development Framework

A LangGraph-orchestrated crew of specialized LLM agents that take a feature request from spec to a security-reviewed pull request: **Product Manager → Coder → Test Writer → Security Auditor**, each running in an isolated Docker sandbox for code execution.

## Why this exists
Single-shot LLM coding prompts don't scale to real SDLC work. This framework models the software lifecycle as a graph of specialized agents that hand off structured artifacts (spec → diff → test report → audit report), with a human approval gate before anything merges.

## Architecture
```
User Request
   │
   ▼
[Product Manager Agent] ──► writes acceptance criteria (spec.json)
   │
   ▼
[Coder Agent] ──► implements against spec, runs in Docker sandbox
   │
   ▼
[Test Writer Agent] ──► generates + runs pytest suite, reports coverage
   │
   ▼
[Security Auditor Agent] ──► static analysis (Bandit) + LLM review
   │
   ▼
Human approval gate ──► PR opened via GitHub API
```

## Tech stack
- Python 3.11+, LangGraph for agent orchestration
- Anthropic API (Claude) as the underlying model for each agent
- Docker for sandboxed code execution (no agent runs code on the host)
- Bandit for static security analysis
- GitHub REST API for PR creation

## Getting started
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add your ANTHROPIC_API_KEY and GITHUB_TOKEN
docker compose build sandbox
python examples/run_demo.py --request "Add a rate limiter to the /api/upload endpoint"
```

## Project status
This is a scaffold: agent roles, the LangGraph state machine, and the sandbox executor interface are implemented. The Docker sandbox currently executes Python only; extend `src/tools/sandbox_executor.py` for other languages. Prompts in each agent file are starting points — tune them against your own codebase before trusting generated PRs.

## Repo layout
```
src/agents/          one file per agent role
src/orchestrator.py  LangGraph state graph wiring the agents together
src/tools/           sandboxed execution + git/GitHub helpers
tests/               unit tests for the orchestrator and tools
examples/run_demo.py end-to-end CLI demo
```

## Safety notes
- Sandbox containers run with `--network none` and a read-only root filesystem by default (see `docker-compose.yml`).
- The Security Auditor agent is a review aid, not a substitute for human review — nothing merges without the approval gate.

## License
MIT — see `LICENSE`.
