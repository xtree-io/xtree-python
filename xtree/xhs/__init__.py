"""AUTO-GENERATED `xhs` platform client."""

from __future__ import annotations

from typing import Any

from xtree._http import HTTPClient
from xtree.types import APIResponse


class XhsAPI:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def notes_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/notes/detail", json=body)

    def notes_search(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/notes/search", json=body)

    def users_profile(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/users/profile", json=body)

    def users_notes(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/users/notes", json=body)

    def notes_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/notes/comments", json=body)

    def notes_sub_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/notes/sub-comments", json=body)

    def topics_list(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/topics/list", json=body)

    def topics_notes(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/topics/notes", json=body)

    def ids_resolve(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/ids/resolve", json=body)

    def search_users(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/search/users", json=body)

    def search_suggestions(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/search/suggestions", json=body)

    def notes_media_download(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/notes/media/download", json=body)

    def feed_home(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/feed/home", json=body)

    def feed_categories(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/feed/categories", json=body)

    def pgy_notes_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/pgy/notes/detail", json=body)

    def pgy_notes_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/pgy/notes/comments", json=body)

    def pgy_bloggers_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/pgy/bloggers/detail", json=body)

    def pgy_bloggers_notes(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/pgy/bloggers/notes", json=body)

    def pgy_bloggers_summary(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/pgy/bloggers/summary", json=body)

    def pgy_bloggers_fans_summary(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/pgy/bloggers/fans-summary", json=body)

    def pgy_bloggers_fans_profile(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/pgy/bloggers/fans-profile", json=body)

    def pgy_bloggers_search(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/pgy/bloggers/search", json=body)

    def pgy_keywords_overview(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/pgy/keywords/overview", json=body)

    def pgy_keywords_daily(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/pgy/keywords/daily", json=body)

    def pgy_keywords_related(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/xhs/pgy/keywords/related", json=body)
