import json
import unittest
from tools import runtime_entry_render as render


class RuntimeEntryRenderTests(unittest.TestCase):
    def test_exact_instruction_block_and_user_message(self):
        entry = "entry instructions"
        core = "core instructions"
        prompt = "continue"
        data = [{"type": "message", "role": "user", "content": [
            {"type": "input_text", "text": "# AGENTS.md instructions for /fixture\n\n<INSTRUCTIONS>\n" + entry + "\n</INSTRUCTIONS>"}]},
                {"type": "message", "role": "user", "content": [
                    {"type": "input_text", "text": prompt}]}]
        result = render.inspect_render(json.dumps(data).encode(), entry, core, prompt)
        self.assertTrue(result["entry_full_in_instruction_block"])
        self.assertFalse(result["core_full_in_instruction_block"])
        self.assertTrue(result["user_prompt_exact"])
        data[0]["role"] = "assistant"
        self.assertFalse(render.inspect_render(json.dumps(data).encode(), entry, core, prompt)
                         ["entry_full_in_instruction_block"])

    def test_reject_non_message_occurrence(self):
        raw = json.dumps([{"type": "other", "text": "# AGENTS.md instructions <INSTRUCTIONS>entry</INSTRUCTIONS>"}]).encode()
        self.assertFalse(render.inspect_render(raw, "entry", "core", "continue")
                         ["entry_full_in_instruction_block"])
        with self.assertRaises(ValueError):
            render.inspect_render(b'{"entry":"entry"}', "entry", "core", "continue")
