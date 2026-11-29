import json
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

PORT = 8123
GRADEBOOK = Path(__file__).resolve().parent.parent / "gradebook.py"


def request(method: str, path: str, payload: dict[str, object] | None = None) -> int:
    body = json.dumps(payload).encode() if payload is not None else None
    headers = {"Content-Type": "application/json"} if body is not None else {}
    req = urllib.request.Request(
        f"http://127.0.0.1:{PORT}{path}",
        data=body,
        headers=headers,
        method=method,
    )
    try:
        with urllib.request.urlopen(req, timeout=2) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code


with tempfile.TemporaryDirectory() as working_directory:
    server = subprocess.Popen(
        [sys.executable, str(GRADEBOOK), str(PORT)],
        cwd=working_directory,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(30):
            try:
                urllib.request.urlopen(
                    f"http://127.0.0.1:{PORT}/students",
                    timeout=0.2,
                )
                break
            except (OSError, urllib.error.URLError):
                time.sleep(0.1)
        else:
            sys.exit(1)

        if request("POST", "/students", {"id": "S1", "name": "Ayesha"}) != 200:
            sys.exit(1)

        trailing_slash = request("GET", "/students/S1/")
        query_string = request("GET", "/students/S1?format=json")
        sys.exit(0 if trailing_slash == 200 and query_string == 200 else 1)
    finally:
        server.terminate()
        server.wait(timeout=5)
