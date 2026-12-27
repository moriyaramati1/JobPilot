from http import HTTPStatus

from fastapi import APIRouter

from api.app.models.statuses import Status
from api.app.routes import HEALTH_ROUTE
from api.app.models.health import HealthStatusResponse

router = APIRouter()


@router.get(
    HEALTH_ROUTE,
    response_model=HealthStatusResponse,
    status_code=HTTPStatus.OK,
)
def get_health() -> HealthStatusResponse:
    return HealthStatusResponse(status=Status.SUCCESS)
