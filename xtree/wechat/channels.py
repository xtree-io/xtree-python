"""WeChat 视频号 endpoints."""

from __future__ import annotations

from typing import Any

from xtree._http import HTTPClient
from xtree.types import APIResponse
from xtree.wechat._helpers import page_body, post, search_body


class WechatChannelsAPI:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def search(
        self,
        *,
        keyword: str,
        page: int = 1,
        session: str | None = None,
        **extra: Any,
    ) -> APIResponse[Any]:
        return post(
            self._http,
            "/wechat/channels/search",
            search_body(keyword=keyword, page=page, session=session, **extra),
        )

    def resolve(self, **body: Any) -> APIResponse[Any]:
        """POST /wechat/channels/resolve — username or url."""
        return post(self._http, "/wechat/channels/resolve", body)

    def feeds(
        self,
        channel_id: str,
        *,
        cursor: str | None = None,
        session: str | None = None,
        **extra: Any,
    ) -> APIResponse[Any]:
        """POST /wechat/channels/feeds/list. 游标分页：首页不传 cursor，之后回传响应的 next_cursor 直到 has_more=false。"""
        body: dict[str, Any] = {"channel_id": channel_id, **extra}
        if cursor is not None:
            body["cursor"] = cursor
        if session is not None:
            body["session"] = session
        return post(self._http, "/wechat/channels/feeds/list", body)

    def feeds_search(
        self,
        channel_id: str,
        *,
        keyword: str,
        page: int = 1,
        cursor: str | None = None,
        **extra: Any,
    ) -> APIResponse[Any]:
        """POST /wechat/channels/feeds/search. channel_id must be v2_…@finder."""
        body = page_body(page=page, channel_id=channel_id, keyword=keyword, **extra)
        if cursor is not None:
            body["cursor"] = cursor
        return post(self._http, "/wechat/channels/feeds/search", body)

    def feed_download_url(self, feed_id: str, **body: Any) -> APIResponse[Any]:
        return post(
            self._http,
            "/wechat/channels/feeds/download",
            {"feed_id": feed_id, **body},
        )

    def live_detail(self, live_id: str, **extra: Any) -> APIResponse[Any]:
        return post(self._http, "/wechat/channels/live-detail", {"live_id": live_id, **extra})

    def live_replays(
        self,
        channel_id: str,
        *,
        page: int = 1,
        **extra: Any,
    ) -> APIResponse[Any]:
        return post(
            self._http,
            "/wechat/channels/live-replays",
            page_body(page=page, channel_id=channel_id, **extra),
        )

    def comments(
        self,
        feed_id: str,
        *,
        page: int = 1,
        **extra: Any,
    ) -> APIResponse[Any]:
        return post(
            self._http,
            "/wechat/channels/feeds/comments",
            page_body(page=page, feed_id=feed_id, **extra),
        )

    def comment_replies(
        self,
        feed_id: str,
        comment_id: str,
        *,
        page: int = 1,
        **extra: Any,
    ) -> APIResponse[Any]:
        return post(
            self._http,
            "/wechat/channels/feeds/sub-comments",
            page_body(page=page, feed_id=feed_id, comment_id=comment_id, **extra),
        )

    def resolve_url(self, *, url: str, **extra: Any) -> APIResponse[Any]:
        return post(self._http, "/wechat/channels/ids/resolve", {"url": url, **extra})

    def feed_title(self, feed_id: str, **body: Any) -> APIResponse[Any]:
        return post(self._http, "/wechat/channels/feeds/title", {"feed_id": feed_id, **body})

    def feed_metrics(self, feed_id: str, **body: Any) -> APIResponse[Any]:
        return post(self._http, "/wechat/channels/feeds/metrics", {"feed_id": feed_id, **body})

    def feed_convert_id(self, **body: Any) -> APIResponse[Any]:
        return post(self._http, "/wechat/channels/feeds/convert-id", body)

    def feed_short_url(self, feed_id: str, **body: Any) -> APIResponse[Any]:
        return post(self._http, "/wechat/channels/feeds/short-link", {"feed_id": feed_id, **body})

    def feed_media(self, **body: Any) -> APIResponse[Any]:
        return post(self._http, "/wechat/channels/feeds/media", body)

    def profile(self, **body: Any) -> APIResponse[Any]:
        return post(self._http, "/wechat/channels/profile", body)

    def principal(self, **body: Any) -> APIResponse[Any]:
        return post(self._http, "/wechat/channels/principal", body)

    def collections(self, **body: Any) -> APIResponse[Any]:
        return post(self._http, "/wechat/channels/collections", body)

    def collection_videos(self, **body: Any) -> APIResponse[Any]:
        return post(self._http, "/wechat/channels/collections/videos", body)
