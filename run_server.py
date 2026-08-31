#!/usr/bin/env python3
"""
Agentic Hackathon Platform — Local Server Runner
Serves the dashboard and documentation hub with live hot-reload friendly zero-config HTTP server.
"""

import http.server
import socketserver
import webbrowser
import os
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


PORT = 8080
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

def main():
    port = PORT
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"Usage: python run_server.py [PORT]")
            sys.exit(1)

    url = f"http://localhost:{port}/dashboard/index.html"
    print("=" * 65)
    print("  🚀 ALL THINGS AGENTIC HACKATHON PLATFORM")
    print("=" * 65)
    print(f"  📂 Root Directory : {BASE_DIR}")
    print(f"  🌐 Dashboard URL   : {url}")
    print(f"  📚 Offline Docs    : http://localhost:{port}/dashboard/docs/all_in_one.html")
    print("=" * 65)
    print("  Press Ctrl+C to stop the server.\n")

    try:
        with socketserver.TCPServer(("", port), Handler) as httpd:
            try:
                webbrowser.open(url)
            except Exception:
                pass
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Server stopped gracefully.")
    except OSError as e:
        print(f"\n❌ Error starting server on port {port}: {e}")
        print("Tip: Try running on another port, e.g.: python run_server.py 8888")

if __name__ == "__main__":
    main()
