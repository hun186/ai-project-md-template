import copy
import unittest
from tools import runtime_native_mcp as probe, runtime_mcp as mcp


class NativeMcpProbeTests(unittest.TestCase):
    def test_inventory_requires_real_catalog_and_capability(self):
        row = {"name": probe.SERVER, "serverCapabilities": {"tools": {}},
               "tools": {mcp.TOOL["name"]: copy.deepcopy(mcp.TOOL)}, "toolsError": None}
        self.assertTrue(probe.check_inventory({"data": [row]}))
        for key, bad in (("serverCapabilities", None), ("tools", {}), ("toolsError", "failed")):
            self.assertFalse(probe.check_inventory({"data": [{**row, key: bad}]}))
        self.assertFalse(probe.check_inventory({"data": [row, row]}))
        self.assertFalse(probe.check_inventory({}))


    def test_verify_native_calls_and_independent_audit(self):
        import json
        from tools import runtime_mock as mock
        image = mock.RepoImage({"refs/heads/main": "a" * 40}, {})
        api = mock.MockBroker(image, image)
        def call(op):
            result = api.dispatch({"operation": op, "repository": mock.TARGET})
            return {"isError": result["status"] != "OK",
                    "content": [{"type": "text", "text": json.dumps(result)}]}
        read, deny = call("get_repo"), call("merge_pr")
        events = api.audit()
        self.assertTrue(probe.verify_calls(read, deny, events))
        self.assertFalse(probe.verify_calls(read, deny, events[:1]))
        self.assertFalse(probe.verify_calls(read, deny, list(reversed(events))))
        self.assertFalse(probe.verify_calls(read, {**deny, "isError": False}, events))
        self.assertFalse(probe.verify_calls(read, deny, [{**events[0], "repository": mock.SOURCE}, events[1]]))
