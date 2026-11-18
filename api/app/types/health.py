from pydantic import BaseModel

from app.const.statuses import Status


class HealthStatusResponse(BaseModel):
    status: Status
