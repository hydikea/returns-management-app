import threading
import unittest
from urllib.request import urlopen
from app import Handler, ThreadingHTTPServer

class TestReturns(unittest.TestCase):
    def test_http(self):
        with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                for path, expected in [("/", "Enter an order"), ("/?order=1001", "Eligible"),
                                       ("/?order=1002", "window closed"), ("/?order=9999", "not found"),
                                       ("/health", '"ok"')]:
                    with self.subTest(path=path), urlopen(f"http://127.0.0.1:{server.server_port}{path}", timeout=3) as response:
                        self.assertIn(expected, response.read().decode())
            finally:
                server.shutdown()
