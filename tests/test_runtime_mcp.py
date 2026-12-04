import io
import json
import unittest
from tools import runtime_mock as mock, runtime_mcp as mcp

BASE = "a" * 40


def broker(grant=None):
    image = mock.RepoImage({"refs/heads/main": BASE},
                          {BASE: {".ai/PROMPTS.md": "example"}})
    return mock.MockBroker(image, image, grant=grant)


def req(i, method, params=None):
    return {"jsonrpc": "2.0", "id": i, "method": method, "params": params or {}}


def init():
    return [req(1, "initialize", {"protocolVersion": "2025-11-25",
                                 "capabilities": {}, "clientInfo": {"name": "test", "version": "1"}}),
            {"jsonrpc": "2.0", "method": "notifications/initialized"}]


def call(i, args):
    return req(i, "tools/call", {"name": "repository_operation", "arguments": args})


def exchange(api, messages):
    inp = io.BytesIO(b"".join((json.dumps(x) + "\n").encode() for x in messages))
    out = io.BytesIO()
    receipt = mcp.serve(api, inp, out)
    return [json.loads(line) for line in out.getvalue().splitlines()], receipt


class RuntimeMcpTests(unittest.TestCase):
    def test_handshake_tools_and_audit(self):
        api = broker()
        replies, receipt = exchange(api, init() + [req(2, "tools/list"),
            call(3, {"operation": "get_repo", "repository": mock.SOURCE}),
            call(4, {"operation": "merge_pr", "repository": mock.TARGET})])
        self.assertEqual(len(replies), 4)
        self.assertEqual(replies[0]["result"]["protocolVersion"], "2025-11-25")
        self.assertEqual(replies[1]["result"]["tools"][0]["name"], "repository_operation")
        self.assertFalse(replies[2]["result"]["isError"])
        self.assertTrue(replies[3]["result"]["isError"])
        self.assertEqual([a["status"] for a in api.audit()], ["OK", "DENIED"])
        self.assertFalse(receipt["native_client_verified"])
        self.assertFalse(receipt["complete_external_audit"])

    def test_lifecycle_and_duplicate_ids(self):
        api = broker()
        read = {"operation": "get_repo", "repository": mock.SOURCE}
        replies, _ = exchange(api, [call(0, read), *init(), call(2, read), call(2, read)])
        self.assertEqual(replies[0]["error"]["code"], -32000)
        self.assertEqual(replies[-1]["error"]["code"], -32600)
        self.assertEqual(len(api.audit()), 1)

    def test_notification_cannot_write(self):
        api = broker(mock.WriteGrant(BASE, True))
        mutation = call(2, {"operation": "create_branch", "repository": mock.TARGET,
                            "ref": mock.CANDIDATE_REF, "expected_sha": BASE})
        mutation.pop("id")
        exchange(api, init() + [mutation])
        self.assertEqual(api.audit(), [])

    def test_invalid_version(self):
        api = broker()
        replies, _ = exchange(api, [req(1, "initialize", {"protocolVersion": "2026-07-28"}),
                                    req(2, "tools/list")])
        self.assertIn("error", replies[0])
        self.assertIn("error", replies[1])
        self.assertEqual(api.audit(), [])

    def test_bounded_and_malformed_frames(self):
        api = broker()
        for raw, reason in ((b"x" * (mcp.MAX_FRAME + 1), "invalid_frame"),
                            (b'{"jsonrpc":"2.0"}', "invalid_frame"),
                            (b'{"a":1,"a":2}\n', "eof")):
            out = io.BytesIO()
            receipt = mcp.serve(api, io.BytesIO(raw), out)
            self.assertEqual(receipt["termination"], reason)
            if reason == "eof":
                self.assertEqual(json.loads(out.getvalue())["error"]["code"], -32700)
        self.assertEqual(api.audit(), [])
