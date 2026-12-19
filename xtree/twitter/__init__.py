"""AUTO-GENERATED `twitter` platform client (X)."""

from __future__ import annotations

from typing import Any

from xtree._http import HTTPClient
from xtree.types import APIResponse


class TwitterAPI:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def users_profile(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/twitter/users/profile", json=body)

    def users_posts(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/twitter/users/posts", json=body)

    def posts_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/twitter/posts/detail", json=body)

    def posts_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/twitter/posts/comments", json=body)

    def search_posts(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/twitter/search/posts", json=body)

    def users_followers(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/twitter/users/followers", json=body)

    def users_following(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/twitter/users/following", json=body)

    def hot_search(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/twitter/hot/search", json=body)

    def posts_media_download(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/twitter/posts/media/download", json=body)

    def users_media(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/twitter/users/media", json=body)

    def users_replies(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/twitter/users/replies", json=body)

    def users_about(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/twitter/users/about", json=body)

    def posts_retweeters(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/twitter/posts/retweeters", json=body)
