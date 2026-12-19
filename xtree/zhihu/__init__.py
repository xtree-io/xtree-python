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

    def questions_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/questions/detail", json=body)

    def questions_answers(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/questions/answers", json=body)

    def answers_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/answers/detail", json=body)

    def answers_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/answers/comments", json=body)

    def comments_sub_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/comments/sub-comments", json=body)

    def pins_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/pins/detail", json=body)

    def columns_comment_config(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/columns/comment-config", json=body)

    def users_profile(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/users/profile", json=body)

    def users_following(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/users/following", json=body)

    def users_followers(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/users/followers", json=body)

    def users_answers(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/users/answers", json=body)

    def users_articles(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/users/articles", json=body)

    def users_included_articles(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/users/included-articles", json=body)

    def users_columns(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/users/columns", json=body)

    def users_follow_questions(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/users/follow-questions", json=body)

    def users_follow_topics(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/users/follow-topics", json=body)

    def users_pins(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/users/pins", json=body)

    def search_contents(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/search/contents", json=body)

    def search_users(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/search/users", json=body)

    def search_topics(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/search/topics", json=body)

    def search_videos(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/search/videos", json=body)

    def search_columns(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/search/columns", json=body)

    def search_suggestions(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/search/suggestions", json=body)

    def search_presets(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/search/presets", json=body)

    def search_discover(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/search/discover", json=body)

    def hot_list(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/zhihu/hot/list", json=body)
