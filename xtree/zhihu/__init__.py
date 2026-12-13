"""Zhihu platform client."""

from __future__ import annotations

from typing import Any

from xtree._http import HTTPClient
from xtree.types import APIResponse


class ZhihuAPI:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def columns_articles(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/columns/articles", json=body)

    def columns_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/columns/detail", json=body)

    def columns_similar(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/columns/similar", json=body)
