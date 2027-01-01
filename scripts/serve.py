#!/usr/bin/env python3
"""Usage: scripts/serve.py [port]  ->  serves the repo on http://127.0.0.1:8765/
Unlike `python3 -m http.server`, it skips the reverse DNS lookup that can stall startup on macOS."""
import functools, http.server, socket, sys
from pathlib import Path

socket.getfqdn = lambda name='': name
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=Path(__file__).resolve().parent.parent)
print(f'http://127.0.0.1:{port}/', flush=True)
http.server.ThreadingHTTPServer(('127.0.0.1', port), handler).serve_forever()
