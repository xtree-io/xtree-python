"""AUTO-GENERATED `media` platform client."""

from __future__ import annotations

from typing import Any

from xtree._http import HTTPClient
from xtree.types import APIResponse


class MediaAPI:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def transcribe(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/media/transcribe", json=body)
