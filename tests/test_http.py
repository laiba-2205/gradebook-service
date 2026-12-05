import json
import threading
from http.server import HTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import pytest

import gradebook


@pytest.fixture
def base_url():
    server = HTTPServer(("127.0.0.1", 0), gradebook.Handler)
    thread = threading.Thread(target=server.serve_forever)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        thread.join()
        server.server_close()


def send(base_url, method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    request = Request(
        f"{base_url}{path}",
        data=data,
        method=method,
        headers={"Content-Type": "application/json"} if data is not None else {},
    )
    with urlopen(request) as response:
        return response.status, json.loads(response.read())


def test_body_that_is_not_utf8_is_a_bad_request(base_url):
    request = Request(
        f"{base_url}/students",
        data=b"\x80\x81\x82",
        method="POST",
    )

    with pytest.raises(HTTPError) as error:
        urlopen(request)

    assert error.value.code == 400


def test_report_lists_students_and_percentages_in_insertion_order(
    base_url, monkeypatch
):
    monkeypatch.setattr(
        gradebook,
        "STATE",
        {"students": {}, "assessments": {}, "marks": []},
    )
    monkeypatch.setattr(gradebook, "save", lambda: None)

    assert send(base_url, "POST", "/students", {"id": "S2", "name": "Bilal"})[0] == 200
    assert send(base_url, "POST", "/students", {"id": "S1", "name": "Ayesha"})[0] == 200
    assert (
        send(
            base_url,
            "POST",
            "/assessments",
            {"id": "A1", "title": "Quiz", "weight": 10, "total": 20},
        )[0]
        == 200
    )
    assert (
        send(
            base_url,
            "POST",
            "/marks",
            {"student": "S2", "assessment": "A1", "score": 15},
        )[0]
        == 200
    )

    status, rows = send(base_url, "GET", "/report")

    assert status == 200
    assert rows == [
        {"id": "S2", "name": "Bilal", "pct": "7.5"},
        {"id": "S1", "name": "Ayesha", "pct": "0"},
    ]


@pytest.mark.parametrize(
    "path",
    ["/students/S1", "/students/S1/", "/students/S1?format=json"],
)
def test_get_student_routes_accept_trailing_slash_and_query(
    base_url, monkeypatch, path
):
    state = {
        "students": {"S1": {"id": "S1", "name": "Ayesha", "joined": ""}},
        "assessments": {},
        "marks": [],
    }
    monkeypatch.setattr(gradebook, "STATE", state)

    with urlopen(f"{base_url}{path}") as response:
        assert response.status == 200