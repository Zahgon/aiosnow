import asyncio
from concurrent.futures import ThreadPoolExecutor
from mimetypes import guess_type
from typing import Any, Union

from aiosnow.query import Condition, Selector
from aiosnow.request import Response, methods

from .._base import BaseTableModel
from .file import FileHandler, FileReader, FileWriter
from .schema import AttachmentModelSchema


class AttachmentModel(BaseTableModel, AttachmentModelSchema):
    """Attachment API Model"""

    def __init__(self, *args: Any, **kwargs: Any):
        self.io_pool_exc = ThreadPoolExecutor(max_workers=10)
        self.loop = asyncio.get_running_loop()
        super(AttachmentModel, self).__init__(*args, **kwargs)

    async def create(self, payload: dict) -> Response:
        raise AttributeError(
            "Attachment doesn't support create(), use upload() instead"
        )

    async def update(self, selection: Union[Condition, str], payload: dict) -> Response:
        raise AttributeError("Attachment doesn't support update()")


    async def download(
        self, selection: Union[Selector, Condition, str], dst_dir: str = "."
    ) -> FileHandler:
        """Download file

        Args:
            selection: Attachment selection
            dst_dir: Destination directory

        Returns: FileWriter
        """
        pass

    async def upload(
        self, table_name: str, record_sys_id: str, file_name: str, dir_name: str
    ) -> Response:
        """Upload file

        Args:
            table_name: Table name, e.g. incident
            record_sys_id: Sys id of the record to attach to
            file_name: Source file name
            dir_name: Source directory name

        Returns: ClientResponse
        """
        pass
