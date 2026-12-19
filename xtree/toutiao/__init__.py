"""Toutiao platform client."""

from __future__ import annotations

from typing import Any

from xtree._http import HTTPClient
from xtree.types import APIResponse


class ToutiaoAPI:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def articles_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/toutiao/articles/detail", json=body)

    def posts_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/toutiao/posts/comments", json=body)

    def videos_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/toutiao/videos/detail", json=body)

    def ids_resolve(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/toutiao/ids/resolve", json=body)
