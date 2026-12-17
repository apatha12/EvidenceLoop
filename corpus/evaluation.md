# EvidenceLoop sample: evaluation policy

The small demonstration evaluation checks whether retrieval returns the expected source among its top three passages. It also checks citation coverage and whether unsupported questions produce no matching passages. It is a regression set for this sample corpus, not a statistically representative benchmark.

For a future larger evaluation, measure answer correctness, citation precision and recall, tool-selection accuracy, abstention on unanswerable questions, latency, and token cost. Compare the tool-using agent against a retrieval-only baseline on the same held-out questions.
