# python-expert-developer · v1.0.0

A standalone, MIT-licensed Python implementation agent for Claude Code, Codex CLI, and [MyDevFactory](https://github.com/dimitriskl/mydevfactory). Supports Python, FastAPI, PostgreSQL/pgvector, document ingestion, OCR/RAG workloads and developer tests.

## Install

Install or update MyDevFactory using the pinned installer in its README once a release includes this agent. Both host definitions are installed. Set `agents.backend.name` in the project's `.mydevfactory.json` to `python-expert-developer`, preserving your chosen model and effort. Pair with [python-code-reviewer](https://github.com/dimitriskl/python-code-reviewer) and [python-qa-automation-engineer](https://github.com/dimitriskl/python-qa-automation-engineer) for independent verification. Restart the coding-agent session after setup.

Manual install: clone this repository at the desired immutable commit and copy `.claude/agents/python-expert-developer.md` or `.codex/agents/python-expert-developer.toml` to the corresponding project-relative agent directory. Project scope preserves unrelated projects.

## Verification

Run `python -m unittest discover -s tests -v` using Python 3.11+. These checks cover identifier/version, host instruction parity, and model inheritance; they do not prove live agent behavior.

The agent implements and tests within its assigned scope. It must not impersonate independent review, security review or QA, or send private project data to external services.

## License

MIT.
