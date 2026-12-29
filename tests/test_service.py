"""Starts the service and reads both of its addresses over HTTP."""
import json
import socket
import subprocess
import sys
import time
import unittest
import urllib.error
import urllib.request


class ServiceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with socket.socket() as free:
            free.bind(("127.0.0.1", 0))
            port = free.getsockname()[1]
        cls.address = f"http://127.0.0.1:{port}"
        cls.server = subprocess.Popen([sys.executable, "-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", str(port)])
        cls.addClassCleanup(cls.stop)
        for _ in range(100):
            if cls.server.poll() is not None:
                raise RuntimeError("the service stopped while starting")
            try:
                cls.read("/health")
                return
            except urllib.error.URLError:
                time.sleep(0.1)
        raise RuntimeError("the service did not start in 10 seconds")

    @classmethod
    def stop(cls):
        cls.server.terminate()
        cls.server.wait(timeout=10)

    @classmethod
    def read(cls, path):
        with urllib.request.urlopen(cls.address + path, timeout=5) as answer:
            return answer.status, json.load(answer)

    def test_health(self):
        self.assertEqual(self.read("/health"), (200, {"status": "healthy"}))

    def test_root(self):
        self.assertEqual(self.read("/"), (200, {"service": "cert-python", "ok": True}))


if __name__ == "__main__":
    unittest.main()
