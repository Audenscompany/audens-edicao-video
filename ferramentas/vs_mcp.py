"""Cliente MCP mínimo (HTTP streamable) para o VoiceStudio local."""
import json
import sys
import urllib.request

URL = "http://127.0.0.1:3900/mcp/"
BASE_HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "X-OmniVoice-Client-Id": "claude-code",
}


def _post(payload, session=None, timeout=900):
    headers = dict(BASE_HEADERS)
    if session:
        headers["Mcp-Session-Id"] = session
    req = urllib.request.Request(URL, data=json.dumps(payload).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        sid = r.headers.get("Mcp-Session-Id") or session
        body = r.read().decode("utf-8", "replace")
    msgs = []
    if body.lstrip().startswith("{"):
        msgs.append(json.loads(body))
    else:
        for line in body.splitlines():
            if line.startswith("data:"):
                d = line[5:].strip()
                if d:
                    msgs.append(json.loads(d))
    return sid, msgs


def connect():
    sid, _ = _post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
        "protocolVersion": "2025-06-18", "capabilities": {},
        "clientInfo": {"name": "claude-code", "version": "1.0"}}})
    _post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
    return sid


def call(sid, method, params, rid=2):
    _, msgs = _post({"jsonrpc": "2.0", "id": rid, "method": method, "params": params}, sid)
    for m in msgs:
        if m.get("id") == rid:
            return m
    return msgs


if __name__ == "__main__":
    sid = connect()
    if sys.argv[1] == "list":
        res = call(sid, "tools/list", {})
        for t in res["result"]["tools"]:
            print("##", t["name"], "-", (t.get("description") or "")[:300].replace("\n", " "))
            print("   params:", json.dumps(t.get("inputSchema", {}).get("properties", {}), ensure_ascii=False)[:600])
    else:
        name = sys.argv[1]
        args = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
        res = call(sid, "tools/call", {"name": name, "arguments": args})
        print(json.dumps(res, ensure_ascii=False, indent=1)[:6000])
