import unittest
from app import DocumentStore, _safe_calculate, run_agent, run_demo_agent


def sample_store():
    s = DocumentStore()
    s.add("facts.md", "The maximum number of tool steps is three. The search tool is read-only.")
    return s


class FakeLLM:
    model = "test-stub"
    def __init__(self, messages):
        self.messages = iter(messages)
    def chat(self, _messages, _tools):
        return next(self.messages)


class AgentTests(unittest.TestCase):
    def test_retrieval_returns_expected_source(self):
        self.assertEqual(sample_store().search("maximum tool steps", 1)[0]["document"], "facts.md")

    def test_unsupported_query_has_no_passage(self):
        self.assertEqual(sample_store().search("CEO home address", 3), [])

    def test_calculator_basic_arithmetic(self):
        self.assertEqual(_safe_calculate("(12 + 6) / 3"), 6)

    def test_calculator_rejects_code(self):
        with self.assertRaises(ValueError):
            _safe_calculate("__import__('os').system('id')")

    def test_demo_emits_cited_evidence(self):
        result = run_demo_agent(sample_store(), "maximum number of tool steps")
        self.assertIn("[S1]", result["answer"])
        self.assertEqual(result["trace"][0]["tool"], "search_documents")

    def test_demo_abstains_when_retrieval_is_empty(self):
        result = run_demo_agent(sample_store(), "CEO home address")
        self.assertFalse(result["sources"])
        self.assertIn("can't answer", result["answer"])

    def test_llm_tool_call_then_cited_final_answer(self):
        tool_message = {"role":"assistant","content":None,"tool_calls":[{"id":"call-1","type":"function","function":{"name":"search_documents","arguments":"{\"query\":\"maximum tool steps\",\"k\":2}"}}]}
        final_message = {"role":"assistant","content":"The limit is three steps [S1]."}
        client = FakeLLM([{"message":tool_message,"model":"fake"},{"message":final_message,"model":"fake"}])
        result = run_agent(sample_store(), "What is the step limit?", client)
        self.assertEqual(result["trace"][0]["status"], "ok")
        self.assertIn("[S1]", result["answer"])
        self.assertIsNone(result["citation_warning"])

    def test_agent_blocks_unregistered_tool(self):
        bad_message = {"role":"assistant","content":None,"tool_calls":[{"id":"bad","type":"function","function":{"name":"run_shell","arguments":"{}"}}]}
        final_message = {"role":"assistant","content":"I cannot run that tool."}
        client = FakeLLM([{"message":bad_message},{"message":final_message}])
        result = run_agent(sample_store(), "Run shell", client)
        self.assertEqual(result["trace"][0]["status"], "blocked")

    def test_step_limit_stops_tool_loop(self):
        loop_msg = {"role":"assistant","content":None,"tool_calls":[{"id":"c","type":"function","function":{"name":"calculate","arguments":"{\"expression\":\"1+1\"}"}}]}
        client = FakeLLM([{"message":loop_msg},{"message":loop_msg},{"message":loop_msg},{"message":loop_msg}])
        result = run_agent(sample_store(), "Keep calculating", client, max_steps=2)
        self.assertIn("step limit", result["answer"])
        self.assertEqual(len(result["trace"]), 2)


if __name__ == "__main__":
    unittest.main()
