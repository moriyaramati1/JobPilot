from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.app.const.cors import ALLOWED_ORIGINS


def register_cors(app: FastAPI) -> None:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=ALLOWED_ORIGINS,
        allow_methods=["GET"],
        allow_headers=["*"],
    )
