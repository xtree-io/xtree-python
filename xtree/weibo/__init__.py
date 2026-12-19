"""AUTO-GENERATED `weibo` platform client."""

from __future__ import annotations

from typing import Any

from xtree._http import HTTPClient
from xtree.types import APIResponse


class WeiboAPI:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def users_profile(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/users/profile", json=body)

    def users_posts(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/users/posts", json=body)

    def users_videos(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/users/videos", json=body)

    def posts_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/posts/detail", json=body)

    def posts_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/posts/comments", json=body)

    def posts_sub_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/posts/sub-comments", json=body)

    def topics_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/topics/detail", json=body)

    def topics_stats(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/topics/stats", json=body)

    def hot_search(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/hot/search", json=body)

    def search_posts(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/search/posts", json=body)

    def search_users(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/search/users", json=body)

    def hot_board(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/hot/board", json=body)

    def users_followers(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/users/followers", json=body)

    def users_following(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/users/following", json=body)

    def search_videos(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/search/videos", json=body)

    def search_suggestions(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/search/suggestions", json=body)

    def posts_media_download(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/posts/media/download", json=body)

    def posts_reposts(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/posts/reposts", json=body)

    def posts_likes(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/posts/likes", json=body)

    def users_articles(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/weibo/users/articles", json=body)
