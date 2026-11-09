"""Gera fala no VoiceStudio e salva em WAV: vs_tts.py <saida.wav> <json-args>."""
import base64
import json
import sys

sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from vs_mcp import call, connect  # noqa: E402

out = sys.argv[1]
args = json.loads(sys.argv[2])
sid = connect()
res = call(sid, "tools/call", {"name": "generate_speech", "arguments": args})
result = res.get("result", {}) if isinstance(res, dict) else {}
saved = False
for c in result.get("content", []):
    if c.get("type") == "resource":
        blob = c.get("resource", {}).get("blob")
        if blob:
            open(out, "wb").write(base64.b64decode(blob))
            saved = True
    elif c.get("type") == "text":
        t = c["text"]
        print("info:", t[:160].encode("ascii", "replace").decode())
        if not saved:
            try:
                d = json.loads(t)
            except Exception:
                d = {}
            b64 = d.get("wav_base64") or d.get("audio_base64") or d.get("audio")
            if b64:
                open(out, "wb").write(base64.b64decode(b64))
                saved = True
    elif c.get("type") == "audio" and c.get("data"):
        open(out, "wb").write(base64.b64decode(c["data"]))
        saved = True
print("salvo" if saved else "NAO SALVO", out, "| erro:", result.get("isError"))
