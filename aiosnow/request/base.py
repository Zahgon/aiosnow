from __future__ import annotations

import logging
import time
from abc import ABC, abstractmethod
from typing import Any, List, Tuple
from urllib.parse import urlencode, urlparse

from aiohttp import ClientSession, client_exceptions

from aiosnow.consts import CONTENT_TYPE
from aiosnow.exceptions import ClientConnectionError, UnexpectedContentType
from aiosnow.request import methods

from .response import Response


class BaseRequest(ABC):
    session: ClientSession
    log = logging.getLogger("aiosnow.request")

    def __init__(
        self,
        api_url: str,
        session: ClientSession,
        fields: dict = None,
        headers: dict = None,
        params: dict = None,
        resolve: bool = False,
    ):
        self.api_url = api_url
        self.session = session
        self.fields = fields or {}
        self.url_segments: List[str] = []
        self._resolve = resolve
        self._default_headers = {"Content-type": CONTENT_TYPE, **(headers or {})}
        self._default_params = params or {}
        self._req_id = f"REQ_{hex(int(round(time.time() * 1000)))}"



    @abstractmethod
    def __repr__(self) -> str:
        pass

    @abstractmethod
    async def send(self, *args: Any, **kwargs: Any) -> Tuple[Response, dict]:
        pass

    @property
    @abstractmethod
    def _method(self) -> str:
        pass




