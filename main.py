"""Birthday film replica - Python static server (port 5173, same as the video).
Run:  python main.py      (optional: python main.py --no-browser)"""
import http.server, socketserver, threading, webbrowser, sys, os, functools

PORT = 5173
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web")

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def main():
    handler = functools.partial(Quiet, directory=ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    try:
        srv = socketserver.TCPServer(("127.0.0.1", PORT), handler)
    except OSError as e:
        sys.exit(f"Port {PORT} is busy ({e}). Close the other program and retry.")
    url = f"http://localhost:{PORT}"
    print(f"Serving {url}  (Ctrl+C to stop)")
    if "--no-browser" not in sys.argv:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try: srv.serve_forever()
    except KeyboardInterrupt: print("\nBye")
    finally: srv.server_close()

if __name__ == "__main__":
    main()
