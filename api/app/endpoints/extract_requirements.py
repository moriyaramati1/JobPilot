from collections.abc import Callable
from functools import wraps
from http import HTTPStatus

from fastapi import APIRouter, HTTPException
from google.genai._interactions import APIError, APITimeoutError
from pydantic import ValidationError

from api.app.ai.llm import complete
from api.app.const.prompts import EXTRACT_REQUIREMENT_PROMPT
from api.app.models.job_requirements import JobRequirementsResponse
from api.app.routes import EXTRACT_REQUIREMENT

MAX_ATTEMPTS = 2

router = APIRouter()


def handle_llm_errors(func: Callable):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except APITimeoutError as exc:  # subclass of APIError, so it goes first
            raise HTTPException(
                status_code=HTTPStatus.GATEWAY_TIMEOUT,
                detail="Model request timed out",
            ) from exc
        except APIError as exc:
            raise HTTPException(
                status_code=HTTPStatus.BAD_GATEWAY,
                detail="Model service error",
            ) from exc

    return wrapper


@router.post(
    EXTRACT_REQUIREMENT,
    response_model=JobRequirementsResponse,
    status_code=HTTPStatus.OK,
)

@handle_llm_errors
def extract_requirement(job_description: str) -> JobRequirementsResponse | None:
    prompt = job_description
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            return complete(EXTRACT_REQUIREMENT_PROMPT, prompt, JobRequirementsResponse)
        except ValidationError as exc:
            if attempt == MAX_ATTEMPTS:
                raise HTTPException(
                    status_code=HTTPStatus.BAD_GATEWAY,
                    detail="Could not extract requirements from the job posting",
                ) from exc
            prompt = f"{job_description}\n\nYour previous answer was invalid, fix it:\n{exc}"
