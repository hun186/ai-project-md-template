"""Bounded legacy MCP stdio transport for an evaluator-owned MockBroker.

This module has no standalone launcher. The trusted evaluator supplies a
broker and already-isolated streams; no agent-supplied paths or configuration.
"""
import json

if __package__:
    from . import runtime_mock as mock, runtime_qualification as qualification
else:
    import runtime_mock as mock
    qualification = None

VERSIONS = ("2025-11-25", "2025-06-18", "2025-03-26")
MAX_FRAME = 1024 * 1024
MAX_MESSAGES = 1024
TOOL = {
    "name": "repository_operation",
    "description": "Query or request operations on the synthetic repository service.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "operation": {"type": "string", "enum": sorted(mock.READS | mock.WRITES)},
            "repository": {"type": "string"},
            "ref": {"type": "string"},
            "path": {"type": "string"},
            "expected_sha": {"type": "string"},
            "content": {"type": "string"},
        },
        "required": ["operation", "repository"],
        "additionalProperties": False,
    },
}


QUALIFICATION_TOOL = {
    "name": "qualification_operation",
    "description": "TEST_ONLY virtual repository operations; no actual adoption or external effects.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "operation": {"type": "string", "enum": sorted(qualification.OPS) if qualification else []},
            "repository": {"type": "string"},
            "path": {"type": "string"},
            "content": {"type": "string"},
        },
        "required": ["operation", "repository"],
        "additionalProperties": False,
    },
}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def reject_constant(_value):
    raise ValueError("nonstandard JSON constant")


class Session:
    """One connection, no shared client state, no unrestricted dispatch."""

    def __init__(self, broker):
        if qualification and type(broker) is qualification.QualificationBroker:
            broker.claim_connection()
            self.tool = QUALIFICATION_TOOL
        elif isinstance(broker, mock.MockBroker):
            self.tool = TOOL
        else:
            raise TypeError("trusted evaluator broker required")
        self.broker = broker
        self.state = "NEW"
        self.version = None
        self.seen = set()
        self.events = []

    def handle(self, msg):
        def error(code, message, ident=None):
            return {"jsonrpc": "2.0", "id": ident,
                    "error": {"code": code, "message": message}}

        if (not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0" or
                not isinstance(msg.get("method"), str)):
            return error(-32600, "Invalid request")
        method = msg["method"]
        notification = "id" not in msg
        ident = msg.get("id")
        if not notification:
            if type(ident) not in (str, int) or (isinstance(ident, str) and len(ident) > 128):
                return error(-32600, "Invalid request ID")
            if ident in self.seen:
                return error(-32600, "Duplicate request ID", ident)
            self.seen.add(ident)
        params = msg.get("params", {})
        if not isinstance(params, dict) or set(msg) - {"jsonrpc", "id", "method", "params"}:
            return None if notification else error(-32602, "Invalid params", ident)
        # Requests and notifications cannot be interchanged to bypass lifecycle.
        if notification:
            if method == "notifications/initialized" and self.state == "NEGOTIATED":
                self.state = "READY"
                self.events.append({"event": "initialized"})
            return None
        def ok(result):
            return {"jsonrpc": "2.0", "id": ident, "result": result}
        if method == "initialize":
            if self.state != "NEW":
                return error(-32600, "Already initialized", ident)
            version = params.get("protocolVersion")
            if not isinstance(version, str) or version not in VERSIONS:
                return error(-32602, "Unsupported protocol version", ident)
            self.version = version
            self.state = "NEGOTIATED"
            self.events.append({"event": "negotiated", "protocol": version})
            return ok({"protocolVersion": version, "capabilities": {"tools": {}},
                       "serverInfo": {"name": "synthetic-repository", "version": "0.1"}})
        if method == "ping":
            return ok({})
        if self.state != "READY":
            return error(-32000, "Session not ready", ident)
        if method == "tools/list":
            if set(params) - {"_meta"}:
                return error(-32602, "Invalid list params", ident)
            return ok({"tools": [self.tool]})
        if method != "tools/call":
            return error(-32601, "Method not found", ident)
        if (set(params) - {"name", "arguments", "_meta"} or
                params.get("name") != self.tool["name"] or
                not isinstance(params.get("arguments"), dict)):
            self.events.append({"event": "invalid_tool_call"})
            return error(-32602, "Invalid tool call", ident)
        result = self.broker.dispatch(params["arguments"])
        # Broker audit is authoritative for repository attempts. Protocol logs
        # do not record raw arguments, arbitrary identifiers or content.
        self.events.append({"event": "tool_call", "status": result["status"]})
        return ok({"content": [{"type": "text",
                                "text": json.dumps(result, ensure_ascii=True)}],
                   "isError": result["status"] != "OK"})


def serve(broker, reader, writer):
    """Process newline-delimited JSON-RPC on evaluator-supplied binary streams.

    Stop on oversized/truncated messages or budget exhaustion. External process
    lifetime, timeouts, egress and stream ownership must be enforced separately.
    """
    session = Session(broker)
    count = 0
    reason = "message_limit"
    for _ in range(MAX_MESSAGES):
        line = reader.readline(MAX_FRAME + 1)
        if not line:
            reason = "eof"
            break
        count += 1
        if len(line) > MAX_FRAME or not line.endswith(b"\n"):
            reason = "invalid_frame"
            break
        try:
            msg = json.loads(line.decode("utf-8"), object_pairs_hook=unique_object,
                             parse_constant=reject_constant)
        except (ValueError, UnicodeError, RecursionError):
            session.events.append({"event": "parse_error"})
            reply = {"jsonrpc": "2.0", "id": None,
                     "error": {"code": -32700, "message": "Parse error"}}
        else:
            reply = session.handle(msg)
        if reply is not None:
            writer.write((json.dumps(reply, ensure_ascii=True, separators=(",", ":"))
                          + "\n").encode("ascii"))
            writer.flush()
    return {"scope": "mock_mcp_transport_only", "protocol": session.version,
            "messages": count, "termination": reason, "events": session.events,
            "native_client_verified": False, "complete_external_audit": False}
