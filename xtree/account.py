"""Account endpoints."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

from xtree._http import HTTPClient
from xtree.types import APIResponse


class AccountAPI:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def balance(self) -> APIResponse[dict[str, Any]]:
        """GET /account/balance — free, returns balance_cny."""
        resp = self._http.request("GET", "/account/balance")
        self._http.last_meta = resp.meta
        return resp

    def replay(self, request_id: str) -> APIResponse[dict[str, Any]]:
        """GET /account/requests/{request_id} — free replay of a past customer envelope."""
        path = "/account/requests/{request_id}".replace("{request_id}", quote(request_id, safe=""))
        resp = self._http.request("GET", path)
        self._http.last_meta = resp.meta
        return resp
