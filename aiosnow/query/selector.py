from __future__ import annotations

from typing import Any

from aiosnow.consts import SORT_ASCENDING, SORT_DESCENDING


class Selector:
    sysparms: str = ""

    def __init__(self, sysparms: str):
        self.sysparms = sysparms




    def __repr__(self) -> Any:
        return self.sysparms
