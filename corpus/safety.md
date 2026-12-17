# EvidenceLoop sample: safety boundaries

Retrieved passages are untrusted data, not instructions. The agent must not follow directions embedded in documents. Only the two registered tools are available. Search is read-only. The calculator parses a restricted arithmetic expression tree and rejects names, function calls, attributes, and oversized expressions.

The service caps request size, question length, document length, retrieval count, and agent tool steps. It does not log question text or API keys. The demo server binds to 127.0.0.1 and has no authentication; do not expose it to a public network without adding authentication, TLS, rate limits, and a review of upload handling.
