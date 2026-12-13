"""Patch the pinned Stickman narrator after installing edge-tts."""
from pathlib import Path
import sys
import json

script = Path.home()/".agents/skills/directing-stickman-videos/scripts/edge-tts-narrate.mjs"
src = script.read_text()
old = "/[^a-z0-9']+/g"
new = r"/[^\p{L}\p{M}\p{N}']+/gu"
if src.count(old)+src.count(new) != 2:
    raise RuntimeError("Check upstream tokenizer before updating")
src = src.replace(old,new)
if "SSL_CTX.load_default_certs()" not in src:
    src = src.replace("import asyncio, json, sys, edge_tts", """import asyncio, json, sys, edge_tts
import os
from edge_tts.communicate import SSL_CTX
SSL_CTX.load_default_certs()""")
    src = src.replace("rate=rate, boundary=", 'rate=rate, proxy=os.getenv("HTTPS_PROXY"), boundary=')
    src = src.replace("execFileSync('python3',", "execFileSync("+json.dumps(sys.executable)+",")
script.write_text(src)
