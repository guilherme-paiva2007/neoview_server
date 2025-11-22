from enum import Enum
from typing import Optional, Any
from http import HTTPStatus
from flask import Response
import json

class Status(Enum):
    OKAY = "okay"
    ERROR = "error"

def response(
    status: Status,
    data: Optional[Any] = None,
    error: Optional[Any] = None,
    code: Optional[HTTPStatus | int] = None
):
    response: dict = {
        "status": status.value,
    }
    if (data != None): response["data"] = data
    if (error != None): response["error"] = error

    return Response(
        json.dumps(response),
        mimetype="application/json",
        status= code or (HTTPStatus.OK if status == Status.OKAY else HTTPStatus.BAD_REQUEST)
    )