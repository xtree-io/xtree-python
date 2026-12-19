"""AUTO-GENERATED `instagram` platform client."""

from __future__ import annotations

from typing import Any

from xtree._http import HTTPClient
from xtree.types import APIResponse


class InstagramAPI:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def users_profile(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/users/profile", json=body)

    def users_posts(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/users/posts", json=body)

    def posts_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/posts/detail", json=body)

    def posts_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/posts/comments", json=body)

    def search_users(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/search/users", json=body)

    def posts_sub_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/posts/sub-comments", json=body)

    def users_followers(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/users/followers", json=body)

    def users_following(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/users/following", json=body)

    def users_reels(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/users/reels", json=body)

    def users_tagged(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/users/tagged", json=body)

    def search_reels(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/search/reels", json=body)

    def topics_search(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/topics/search", json=body)

    def search_posts(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/search/posts", json=body)

    def search_music(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/search/music", json=body)

    def search_locations(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/search/locations", json=body)

    def users_similar(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/users/similar", json=body)

    def posts_media_download(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/posts/media/download", json=body)

    def users_stories(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/users/stories", json=body)

    def users_highlights(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/users/highlights", json=body)

    def highlights_stories(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/highlights/stories", json=body)

    def users_about(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/users/about", json=body)

    def posts_likes(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/posts/likes", json=body)

    def topics_posts(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/instagram/topics/posts", json=body)
