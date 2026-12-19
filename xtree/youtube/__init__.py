"""AUTO-GENERATED `youtube` platform client."""

from __future__ import annotations

from typing import Any

from xtree._http import HTTPClient
from xtree.types import APIResponse


class YoutubeAPI:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def channels_videos(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/channels/videos", json=body)

    def channels_shorts(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/channels/shorts", json=body)

    def channels_streams(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/channels/streams", json=body)

    def search_channels(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/search/channels", json=body)

    def videos_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/videos/detail", json=body)

    def videos_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/videos/comments", json=body)

    def channels_profile(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/channels/profile", json=body)

    def videos_download(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/videos/download", json=body)

    def videos_transcript(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/videos/transcript", json=body)

    def search_videos(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/search/videos", json=body)

    def videos_sub_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/videos/sub-comments", json=body)

    def search_shorts(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/search/shorts", json=body)

    def videos_related(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/videos/related", json=body)

    def search_suggestions(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/search/suggestions", json=body)

    def channels_posts(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/channels/posts", json=body)

    def posts_detail(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/posts/detail", json=body)

    def posts_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/posts/comments", json=body)

    def posts_sub_comments(self, **body: Any) -> APIResponse[Any]:
        return self._http.request("POST", "/youtube/posts/sub-comments", json=body)
