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


def test_body_that_is_not_utf8_is_a_bad_request(base_url):
    request = Request(
        f"{base_url}/students",
        data=b"\x80\x81\x82",
        method="POST",
    )

    with pytest.raises(HTTPError) as error:
        urlopen(request)

    assert error.value.code == 400