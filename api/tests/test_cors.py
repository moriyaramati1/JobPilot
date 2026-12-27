from http import HTTPStatus

from fastapi.testclient import TestClient

from api.app.const.cors import ALLOWED_ORIGINS
from api.app.routes import HEALTH_ROUTE

ALLOW_ORIGIN_HEADER = "access-control-allow-origin"
ALLOWED_ORIGIN = ALLOWED_ORIGINS[0]
DISALLOWED_ORIGIN = "http://evil.example"


def test_cors_allows_configured_origin(client: TestClient) -> None:
    response = client.get(HEALTH_ROUTE, headers={"Origin": ALLOWED_ORIGIN})

    assert response.status_code == HTTPStatus.OK
    assert response.headers[ALLOW_ORIGIN_HEADER] == ALLOWED_ORIGIN


def test_cors_rejects_unknown_origin(client: TestClient) -> None:
    response = client.get(HEALTH_ROUTE, headers={"Origin": DISALLOWED_ORIGIN})

    assert ALLOW_ORIGIN_HEADER not in response.headers


def test_cors_preflight_from_allowed_origin(client: TestClient) -> None:
    response = client.options(
        HEALTH_ROUTE,
        headers={
            "Origin": ALLOWED_ORIGIN,
            "Access-Control-Request-Method": "GET",
        },
    )

    assert response.status_code == HTTPStatus.OK
    assert response.headers[ALLOW_ORIGIN_HEADER] == ALLOWED_ORIGIN
