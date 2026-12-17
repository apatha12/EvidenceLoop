"""Small deterministic retrieval/abstention evaluation for the included corpus."""
import json
from pathlib import Path
from app import load_store, run_demo_agent

ROOT = Path(__file__).resolve().parent
CASES = json.loads((ROOT / "eval_questions.json").read_text(encoding="utf-8"))
store = load_store()
hits = 0
answerable_n = 0
unsupported_abstentions = 0
unsupported_n = 0
for case in CASES:
    passages = store.search(case["question"], 3)
    if case["answerable"]:
        answerable_n += 1
        found = any(p["document"] == case["expected_document"] for p in passages)
        hits += int(found)
        print(f"{'HIT ' if found else 'MISS'} expected={case['expected_document']} query={case['question']}")
    else:
        unsupported_n += 1
        result = run_demo_agent(store, case["question"])
        abstained = not result["sources"]
        unsupported_abstentions += int(abstained)
        print(f"{'ABSTAIN ' if abstained else 'FALSE SUPPORT '} query={case['question']}")
print(f"\nretrieval hit@3: {hits}/{answerable_n} = {hits/answerable_n:.1%}")
print(f"unsupported abstention: {unsupported_abstentions}/{unsupported_n} = {unsupported_abstentions/unsupported_n:.1%}")
