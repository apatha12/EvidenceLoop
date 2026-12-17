# EvidenceLoop test results

Run date: 2026-12-16

## Automated checks

- Unit tests: **9 passed, 0 failed** (`python -m unittest discover -s tests -v`).
- Retrieval hit@3 on the seven answerable sample questions: **7/7 (100%)**.
- Abstention on two unanswerable sample questions: **2/2 (100%)**.
- Agent orchestration checked with a fake LLM: tool call, tool result, cited final answer, unregistered-tool rejection, and maximum-step stop.
- Calculator checks: basic arithmetic succeeds; Python code execution attempt is rejected.

## HTTP smoke checks

- `GET /api/status`: **200**, three included documents, no live LLM key configured.
- `POST /api/ask`: **200**, demo mode, search trace and evidence returned.
- `POST /api/documents`: **201**, temporary text source accepted in memory.
- `GET /`: serves the local HTML interface.

## Interpretation

These are small-corpus functional checks, not proof of production accuracy. No live LLM API call was made; the LLM tool-call flow was tested using a deterministic fake client. Metrics describe the included nine-case evaluation set only.
