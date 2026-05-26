from typing import Any, AsyncGenerator

from aiosnow.consts import DEFAULT_LIMIT, DEFAULT_PAGE_SIZE
from aiosnow.request import GetRequest


class Pagestream(GetRequest):
    """Aiosnow Pagestream

    The Pagestream object behaves much like a stream, it's memory friendly and yields deserialized
    chunks of records using the ServiceNow pagination system.

    Attributes:
        page_size (int): Number of records in each page
    """

    exhausted = False

    def __init__(self, *args: Any, page_size: int = DEFAULT_PAGE_SIZE, **kwargs: Any):
        self._limit_total = kwargs.pop("limit", DEFAULT_LIMIT)
        self._offset_initial = kwargs.get("offset", 0)
        super(Pagestream, self).__init__(*args, **kwargs)
        self._limit = page_size

    def __repr__(self) -> str:
        params = (
            f"query: {self.query or None}, limit: {self._limit_total}, "
            f"offset: {self.offset}, page_size: {self._limit}"
        )
        return self._format_repr(params)

