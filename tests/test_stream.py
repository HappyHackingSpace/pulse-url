import http.server
import threading
import time

import pytest

from pulse_url.checker import Status, check_url


class _EndlessStreamHandler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        self.send_response(200)
        self.send_header("Transfer-Encoding", "chunked")
        self.end_headers()
        # Writes more often than the client timeout, like a live stream.
        try:
            while not self.server.stopping.is_set():
                self.wfile.write(b"5\r\nhello\r\n")
                self.wfile.flush()
                time.sleep(0.1)
        except OSError:
            pass

    def log_message(self, *args):
        pass


@pytest.fixture
def stream_server():
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _EndlessStreamHandler)
    server.daemon_threads = True
    server.stopping = threading.Event()
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield server
    server.stopping.set()
    server.shutdown()
    server.server_close()


def test_endless_stream_returns_without_reading_the_body(stream_server):
    url = f"http://127.0.0.1:{stream_server.server_address[1]}/"
    result: list = []
    worker = threading.Thread(
        target=lambda: result.append(check_url(url, timeout=1.0)), daemon=True
    )
    worker.start()
    worker.join(5)

    assert not worker.is_alive(), "check_url kept reading the stream"
    assert result[0].status == Status.OK
    assert result[0].status_code == 200
