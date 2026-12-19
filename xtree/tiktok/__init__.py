"""AUTO-GENERATED `tiktok` platform client."""

from __future__ import annotations

from typing import Any

from xtree._http import HTTPClient
from xtree.types import APIResponse


class TiktokAPI:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def videos_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/videos/detail", json=body)

    def videos_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/videos/comments", json=body)

    def videos_sub_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/videos/sub-comments", json=body)

    def search_videos(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/search/videos", json=body)

    def users_profile(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/users/profile", json=body)

    def users_posts(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/users/posts", json=body)

    def videos_download(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/videos/download", json=body)

    def search_users(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/search/users", json=body)

    def topics_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/topics/detail", json=body)

    def topics_videos(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/topics/videos", json=body)

    def videos_metrics(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/videos/metrics", json=body)

    def users_followers(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/users/followers", json=body)

    def users_following(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/users/following", json=body)

    def search_music(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/search/music", json=body)

    def search_topics(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/search/topics", json=body)

    def users_similar(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/users/similar", json=body)

    def hot_search(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/hot/search", json=body)

    def ids_resolve(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/ids/resolve", json=body)

    def ids_user(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/ids/user", json=body)

    def music_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/music/detail", json=body)

    def music_videos(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/music/videos", json=body)

    def users_reposts(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/tiktok/users/reposts", json=body)
