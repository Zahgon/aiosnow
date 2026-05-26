from typing import Any

from . import methods
from .base import BaseRequest


class PatchRequest(BaseRequest):
    _method = methods.PATCH

    def __init__(self, *args: Any, object_id: str, payload: str, **kwargs: Any):
        super(PatchRequest, self).__init__(*args, **kwargs)
        self.payload = payload
        self.object_id = object_id
        self.url_segments.append(object_id)

    def __repr__(self) -> str:
        return self._format_repr(
            f"object_id: {self.object_id}, payload: {self.payload}"
        )

