"""A local document server: real HTTP, controllable latency, an optional concurrency limit."""
import json
import threading
import time
from collections.abc import Iterator
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import parse_qs, urlparse


class _Server(ThreadingHTTPServer):
    daemon_threads = True
    request_queue_size = 256

    def handle_error(self, request: Any, client_address: Any) -> None:
        pass                       # a client that gave up is not an error here


@contextmanager
def serve(delay: float = 0.1, max_inflight: int = 1000) -> Iterator[str]:
    """Run the server in a background thread; yield its base URL."""
    inflight = 0
    lock = threading.Lock()

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            nonlocal inflight
            url = urlparse(self.path)
            wait = float(parse_qs(url.query).get("delay", [str(delay)])[0])
            with lock:
                inflight += 1
                busy = inflight > max_inflight
            try:
                doc_id = url.path.rsplit("/", 1)[-1]
                if busy:
                    self.reply(429, {"error": "too many requests"})
                    return
                time.sleep(wait)
                if doc_id.startswith("missing"):
                    self.reply(404, {"error": f"no document {doc_id}"})
                elif doc_id.startswith("broken"):
                    self.reply(500, {"error": "internal error"})
                else:
                    self.reply(200, {"doc_id": doc_id, "title": doc_id.replace("-", " ").title(),
                                     "text": f"Text of {doc_id}. " * 20})
            finally:
                with lock:
                    inflight -= 1

        def reply(self, status: int, body: dict[str, str]) -> None:
            data = json.dumps(body).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, format: str, *args: Any) -> None:
            pass

    server = _Server(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()
