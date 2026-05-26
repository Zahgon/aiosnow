import os
from typing import Any, Union

from aiosnow.client import Client
from aiosnow.models import AttachmentModel
from aiosnow.models.attachment.file import FileHandler
from aiosnow.query import Condition, Selector
from aiosnow.request import Response

from .._base.table import BaseTableModel


class TableModel(BaseTableModel):
    def __init__(self, client: Client, attachment: bool = True, **kwargs: Any):
        if attachment:
            self._attachment = AttachmentModel(
                client, table_name=kwargs.get("table_name")
            )

        super(TableModel, self).__init__(client, **kwargs)


    async def upload_file(
        self, selection: Union[Selector, Condition, str], path: str
    ) -> Response:
        """Upload incident attachment

        Args:
            selection: Attachment selection
            path: Source file path

        Returns:
            Response
        """
        pass

    async def download_file(
        self, selection: Union[Selector, Condition, str], dst_dir: str = "."
    ) -> FileHandler:
        """Download incident attachment

        Args:
            selection: Attachment selection
            dst_dir: Destination directory

        Returns:
            FileHandler object
        """
        pass

    async def get_attachments(
        self, selection: Union[Selector, Condition, str] = None, **kwargs: Any
    ) -> Response:
        """Returns list of attachments for this table

        Args:
            selection: Attachment selection
            **kwargs: arguments to pass along to AttachmentModel

        Returns:
            Response object
        """
        pass

    async def get_attachment(
        self, selection: Union[Selector, Condition, str] = None, **kwargs: Any
    ) -> Response:
        """Returns Response if the given condition yielded exactly one attachment

        Args:
            selection: Attachment selection
            **kwargs: arguments to pass along to AttachmentModel

        Returns:
            Response object
        """
        pass

