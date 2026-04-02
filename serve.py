#!/usr/bin/env python3
"""
Local dev server for this project.

- Serves the project folder on http://127.0.0.1:8080/ (same as `python -m http.server`)
- Opens your default browser automatically
- POST /launch-game starts the Pygame app (equivalent to: cd game && python main.py)

Plain `python -m http.server` cannot open the browser or start the game from a web
button (browser security). Use this script instead:

    python serve.py

Requires Python 3.7+ (directory= on SimpleHTTPRequestHandler).
"""
from __future__ import annotations

import http.server
import socketserver
import subprocess
import sys
import threading
import time
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PORT = 8080
GAME_DIR = ROOT / "game"
MAIN_SCRIPT = GAME_DIR / "main.py"


class DevHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_POST(self) -> None:
        if self.path.rstrip("/") != "/launch-game":
            self.send_error(404, "Not Found")
            return
        if not MAIN_SCRIPT.is_file():
            self.send_error(500, "game/main.py not found")
            return
        try:
            # Same as: cd game && python main.py
            kwargs: dict = {
                "args": [sys.executable, str(MAIN_SCRIPT.name)],
                "cwd": str(GAME_DIR),
                "stdin": subprocess.DEVNULL,
            }
            if sys.platform == "win32":
                kwargs["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP  # type: ignore[attr-defined]
            else:
                kwargs["start_new_session"] = True
            subprocess.Popen(**kwargs)
            body = b"ok"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        except OSError as e:
            self.send_error(500, str(e))

    def log_message(self, format: str, *args) -> None:
        sys.stderr.write("%s - - [%s] %s\n" % (self.address_string(), self.log_date_time_string(), format % args))


def main() -> None:
    if not GAME_DIR.is_dir():
        print("Error: game/ directory not found next to serve.py", file=sys.stderr)
        sys.exit(1)

    def open_browser() -> None:
        time.sleep(0.4)
        webbrowser.open(f"http://127.0.0.1:{PORT}/index.html")

    threading.Thread(target=open_browser, daemon=True).start()

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), DevHTTPRequestHandler) as httpd:
        print(f"Serving http://127.0.0.1:{PORT}/  (project root: {ROOT})")
        print("Browser should open shortly. Play Game uses POST /launch-game")
        print("Press Ctrl+C to stop the server.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    main()
