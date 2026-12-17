# EvidenceLoop

EvidenceLoop is a small, local-first research agent that answers from text/Markdown files, exposes its tool trace, cites retrieved passages, and abstains when the corpus does not support an answer.

## Run it

Requires Python 3.10+ and no packages for demo mode.

```bash
cd EvidenceLoop
python app.py
```

Open `http://127.0.0.1:8000`. The included sample corpus loads at startup. With no key, the UI clearly labels the deterministic demo mode; this mode makes no LLM call.

For live tool-calling with the OpenAI API:

```bash
export OPENAI_API_KEY="your-key"
export OPENAI_MODEL="gpt-4o-mini"
python app.py
```

The key is read only by the server process. API use may incur provider charges. Do not commit a real key or put it in browser JavaScript.

## Evaluate

```bash
python -m unittest discover -s tests -v
python evaluate.py
```

`evaluate.py` checks retrieval hit@3 and abstention against the tiny included corpus. It is a demonstration regression set, not a broad benchmark. The unit tests use a fake LLM response sequence, so they verify agent orchestration without spending API tokens.

## Design summary

- Python standard library HTTP server and in-memory document store
- Vanilla HTML, CSS, and JavaScript interface
- BM25-style lexical passage ranking; no embeddings or vector database are claimed
- Allowlisted `search_documents` and restricted arithmetic `calculate` tools
- Maximum of three tool steps, bounded input sizes, safe AST arithmetic, untrusted-document instruction boundary
- OpenAI Chat Completions function calling; default model `gpt-4o-mini` when a key is configured

## Public demo deployment

The repository includes a Render Blueprint in `render.yaml`. In Render, choose **New → Blueprint** and connect this repository. The blueprint configures a public, read-only demo: it binds to `0.0.0.0`, uses the platform-provided `PORT`, labels itself as deterministic demo mode, and disables document uploads. No model API key is required or configured.

The hosted demo has no authentication and uses the same sample corpus for every visitor. Treat it as a portfolio demonstration, not a production service. Render's free web services may spin down when idle, so the first request can take longer to load. Do not add private documents or API keys to the public deployment.

## Local settings

By default, `python app.py` listens only on `127.0.0.1:8000`, permits in-memory text/Markdown uploads for that local session, and makes no LLM call. Hosting sets `HOST=0.0.0.0` and `PUBLIC_DEMO=1`; the server reads its port from `PORT` (default `8000`).

## Development transparency

This starter implementation and guide were created collaboratively with ChatGPT/Codex at the user's request. Review the code and personalize or extend a feature before presenting the work; be ready to explain which design and implementation decisions you made. The optional runtime model was not called during the reported test run.
