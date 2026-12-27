from pydantic import BaseModel

from api.app.models.statuses import Status


class HealthStatusResponse(BaseModel):
    status: Status
