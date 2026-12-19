import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.request
from pathlib import Path

import uvicorn

from site_server import create_app

REPO_ROOT = Path(__file__).resolve().parents[1]
MAX_SITE_BYTES = int(9.5 * 1024 * 1024)
TEST_PORT = 8000


class SiteBuildTests(unittest.TestCase):
    def test_mkdocs_build_size_and_uvicorn_serving(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            site_path = Path(temporary_directory) / "site"

            subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "mkdocs",
                    "build",
                    "--clean",
                    "-d",
                    str(site_path),
                ],
                cwd=REPO_ROOT,
                check=True,
                capture_output=True,
                text=True,
            )

            self.assertTrue((site_path / "index.html").is_file())
            self.assertTrue((site_path / "search" / "search_index.json").is_file())
            self.assertTrue((site_path / "llm" / "prompts" / "index.html").is_file())
            self.assertTrue((site_path / "llm" / "models" / "index.html").is_file())
            self.assertTrue((site_path / "workflows" / "index.html").is_file())
            self.assertTrue((site_path / "archive" / "AdminStuff" / "about" / "index.html").is_file())

            total_bytes = sum(
                p.stat().st_size for p in site_path.rglob("*") if p.is_file()
            )
            self.assertLess(
                total_bytes,
                MAX_SITE_BYTES,
                f"Built site ({total_bytes} bytes) exceeds 9.5 MB limit",
            )

            with socket.socket() as probe:
                try:
                    probe.bind(("127.0.0.1", TEST_PORT))
                    port = TEST_PORT
                except OSError:
                    probe.bind(("127.0.0.1", 0))
                    port = probe.getsockname()[1]

            server = uvicorn.Server(
                uvicorn.Config(
                    create_app(site_path),
                    host="127.0.0.1",
                    port=port,
                    log_level="error",
                    ws="none",
                )
            )
            server_thread = threading.Thread(target=server.run, daemon=True)
            server_thread.start()

            try:
                deadline = time.monotonic() + 10
                while not server.started and server_thread.is_alive():
                    if time.monotonic() >= deadline:
                        self.fail("Uvicorn did not start within 10 seconds")
                    time.sleep(0.01)

                self.assertTrue(server.started, "Uvicorn failed to start")

                base_url = f"http://127.0.0.1:{port}"
                for route, expected_bytes in (
                    ("/", b"Nyble a Day"),
                    ("/llm/prompts/", b"Prompts"),
                    ("/llm/models/", b"Models"),
                    ("/workflows/", b"Workflows"),
                    ("/archive/AdminStuff/about/", b"The Inception"),
                    ("/search/search_index.json", b"docs"),
                ):
                    with urllib.request.urlopen(base_url + route, timeout=5) as resp:
                        self.assertEqual(resp.status, 200, f"Failed on {route}")
                        body = resp.read()
                        self.assertIn(expected_bytes, body, f"Missing content on {route}")
            finally:
                server.should_exit = True
                server_thread.join(timeout=5)

            self.assertFalse(server_thread.is_alive(), "Uvicorn did not stop")


if __name__ == "__main__":
    unittest.main()
