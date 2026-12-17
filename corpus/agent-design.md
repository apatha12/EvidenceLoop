# EvidenceLoop sample: agent design

The demo research agent is named EvidenceLoop. It answers questions using a local, read-only document collection. Each task is limited to three tool steps. The enabled tools are `search_documents` and `calculate`. The search tool returns up to four passages with source labels such as [S1]. The calculator accepts basic arithmetic only.

EvidenceLoop runs with a deterministic demo policy when no API key is configured. With an `OPENAI_API_KEY`, it can use the OpenAI Chat Completions API and the `gpt-4o-mini` model by default. The model may select an allowlisted tool, observe its result, and then answer. The API key stays in the server environment and is never sent to the browser.

The application does not write to user documents, run shell commands, or perform network search. It binds to localhost by default. Uploaded `.txt` and `.md` documents remain in memory and are not persisted across restarts.
