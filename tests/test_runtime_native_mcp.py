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
