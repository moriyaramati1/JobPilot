from http import HTTPStatus

import httpx2
from fastapi import APIRouter
from pydantic import ValidationError

from api.app.ai.llm import complete
from api.app.const.prompts import EXTRACT_REQUIREMENT_PROMPT
from api.app.models.job_requirements import JobRequirementsResponse
from api.app.routes import EXTRACT_REQUIREMENT
from fastapi import  HTTPException

router = APIRouter()


@router.post(
    EXTRACT_REQUIREMENT,
    response_model=JobRequirementsResponse,
    status_code=HTTPStatus.OK,
)
def extract_requirement(job_description : str) -> JobRequirementsResponse:
    try:
        response = complete(EXTRACT_REQUIREMENT_PROMPT ,job_description,JobRequirementsResponse)
    except ValidationError as exc:
        try:
            job_description += '/n'+ exc
            complete(EXTRACT_REQUIREMENT_PROMPT ,job_description,JobRequirementsResponse)

        except ValidationError as exc:
            raise HTTPException(
                status_code=HTTPStatus.BAD_GATEWAY,
                detail="Could not extract requirements from the job posting",
            ) from exc

    except httpx2.TimeoutException as exc:
        raise HTTPException(
            status_code=HTTPStatus.GATEWAY_TIMEOUT,
            detail="Model request timed out",
        ) from exc
    except (httpx2.ConnectError, httpx2.HTTPError) as exc:
        raise HTTPException(
            status_code=HTTPStatus.BAD_GATEWAY,
            detail="Model service error",
        ) from exc

    return response
