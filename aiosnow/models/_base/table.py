import json
from abc import abstractmethod
from typing import Any, AsyncGenerator, Union

from aiosnow.client import Client
from aiosnow.exceptions import (
    DeleteError,
    NoItems,
    PayloadValidationError,
    RequestError,
    SchemaError,
    SelectError,
    TooManyItems,
    UnexpectedResponseContent,
)
from aiosnow.query import Condition, Selector, select
from aiosnow.request import Pagestream, Response, methods

from .._base.model import BaseModel


class BaseTableModel(BaseModel):
    """Abstract table model"""

    def __init__(
        self, client: Client, table_name: str = None, return_only: list = None,
    ):
        self._table_name = table_name
        self._return_only = return_only
        super(BaseTableModel, self).__init__(client)

    @property
    @abstractmethod
    def _api_url(self) -> Any:
        pass

    async def stream(
        self, selection: Union[Selector, Condition, str] = None, **kwargs: Any
    ) -> AsyncGenerator:
        """Stream-like async generator

        Chunk size determines the number of records to fetch in one go.
        Setting a lower chunk size decreases memory usage, but increases the
        number of requests sent to the server.

        Keyword Args:
            selection: aiosnow-compatible query
            limit (int): Maximum number of records to return
            offset (int): Starting record index
            page_size (int): Number of records to fetch in one go

        Yields:
            Chunk of records
        """
        pass

    async def get(
        self, selection: Union[Selector, Condition, str] = None, **kwargs: Any
    ) -> Response:
        """Buffered many

        Fetch and store the entire result in memory.

        Note: It's recommended to use the stream method when dealing with a
        large number of records.

        Keyword Args:
            selection: Aiosnow-compatible query
            limit (int): Maximum number of records to return
            offset (int): Starting record index

        Returns:
            Response
        """
        pass

    async def get_one(
        self, selection: Union[Selector, Condition, str] = None, **kwargs: Any
    ) -> Response:
        """Get one record

        Args:
            selection: aiosnow-compatible query

        Returns:
            Response
        """
        pass

    async def get_object_id(self, value: Union[Selector, Condition, str]) -> str:
        """Get object id by str or Condition

        Immediately return if value is of str type.

        Args:
            value: Condition or str

        Returns:
            Object id
        """
        pass

    async def update(self, selection: Union[Condition, str], payload: dict) -> Response:
        """Update matching record

        Args:
            selection: Condition or ID of object to update
            payload: Update payload

        Returns:
            Response
        """
        pass

    async def create(self, payload: dict) -> Response:
        """Create a new record

        Args:
            payload: New record payload

        Returns:
            Response
        """
        pass

    async def delete(self, selection: Union[Condition, str]) -> Response:
        """Delete matching record

        Args:
            selection: Condition or ID

        Returns:
            Response
        """
        pass
