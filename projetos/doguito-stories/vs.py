"""Cliente mínimo do VoiceStudio (MCP em 127.0.0.1:3900). Uso: from vs import tools, fala"""
import base64, json, urllib.request
U = 'http://127.0.0.1:3900/mcp/'
H = {'Content-Type': 'application/json', 'Accept': 'application/json, text/event-stream', 'X-OmniVoice-Client-Id': 'claude-code'}
def _post(p, sid=None, timeout=900):
    h = dict(H)
    if sid: h['Mcp-Session-Id'] = sid
    r = urllib.request.urlopen(urllib.request.Request(U, json.dumps(p).encode(), h), timeout=timeout)
    return r.headers.get('mcp-session-id'), r
def _json(r):
    for l in r.read().decode().splitlines():
        if l.startswith('data:'):
            d = json.loads(l[5:])
            if 'result' in d or 'error' in d: return d
def sessao():
    sid, r = _post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "claude-code", "version": "1"}}})
    _json(r)
    try: _post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid, 5)
    except Exception: pass
    return sid
def tools():
    sid = sessao(); _, r = _post({"jsonrpc": "2.0", "id": 2, "method": "tools/list"}, sid, 30)
    return _json(r)['result']['tools']
def fala(texto, profile, destino, speed=1.0, steps=64):
    sid = sessao()
    _, r = _post({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "generate_speech", "arguments": {"text": texto, "profile_id": profile, "language": "pt", "steps": steps, "speed": speed}}}, sid)
    d = _json(r)
    res = d.get('result', d)
    for c in res.get('content', []):
        if c.get('type') == 'text':
            try: j = json.loads(c['text'])
            except Exception:
                import ast
                try: j = ast.literal_eval(c['text'])
                except Exception: print(c['text'][:300]); continue
            if 'wav_base64' in j:
                open(destino, 'wb').write(base64.b64decode(j['wav_base64'])); return j.get('duration') or True
            print({k: (str(v)[:120]) for k, v in j.items()})
    sc = res.get('structuredContent') or {}
    if 'wav_base64' in sc:
        open(destino, 'wb').write(base64.b64decode(sc['wav_base64'])); return True
    print(str(d)[:400])
