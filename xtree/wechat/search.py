"""WeChat 搜一搜 endpoints."""

from __future__ import annotations

from typing import Any

from xtree._http import HTTPClient
from xtree.types import APIResponse
from xtree.wechat._helpers import post, search_body


class WechatSearchAPI:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def articles(
        self,
        *,
        keyword: str,
        page: int = 1,
        session: str | None = None,
        **extra: Any,
    ) -> APIResponse[Any]:
        return post(
            self._http,
            "/wechat/search/articles",
            search_body(keyword=keyword, page=page, session=session, **extra),
        )

    def videos(
        self,
        *,
        keyword: str,
        page: int = 1,
        session: str | None = None,
        **extra: Any,
    ) -> APIResponse[Any]:
        return post(
            self._http,
            "/wechat/search/videos",
            search_body(keyword=keyword, page=page, session=session, **extra),
        )

    def mixed(
        self,
        *,
        keyword: str | None = None,
        page: int = 1,
        session: str | None = None,
        **extra: Any,
    ) -> APIResponse[Any]:
        body: dict[str, Any] = {"page": page, **extra}
        if keyword is not None:
            body["keyword"] = keyword
        if session is not None:
            body["session"] = session
        return post(self._http, "/wechat/search/mixed", body)

    def accounts(
        self,
        *,
        keyword: str,
        page: int = 1,
        session: str | None = None,
        **extra: Any,
    ) -> APIResponse[Any]:
        return post(
            self._http,
            "/wechat/search/accounts",
            search_body(keyword=keyword, page=page, session=session, **extra),
        )

    def suggestions(
        self,
        *,
        keyword: str,
        **extra: Any,
    ) -> APIResponse[Any]:
        return post(self._http, "/wechat/search/suggestions", {"keyword": keyword, **extra})

    def index(self, *, keyword: str, **extra: Any) -> APIResponse[Any]:
        return post(self._http, "/wechat/search/index", {"keyword": keyword, **extra})

    def miniprograms(
        self,
        *,
        keyword: str,
        page: int = 1,
        session: str | None = None,
        **extra: Any,
    ) -> APIResponse[Any]:
        return post(
            self._http,
            "/wechat/search/miniprograms",
            search_body(keyword=keyword, page=page, session=session, **extra),
        )

    def lives(
        self,
        *,
        keyword: str,
        page: int = 1,
        session: str | None = None,
        **extra: Any,
    ) -> APIResponse[Any]:
        return post(
            self._http,
            "/wechat/search/lives",
            search_body(keyword=keyword, page=page, session=session, **extra),
        )

    def service_accounts(
        self,
        *,
        keyword: str,
        page: int = 1,
        session: str | None = None,
        **extra: Any,
    ) -> APIResponse[Any]:
        return post(
            self._http,
            "/wechat/search/service-accounts",
            search_body(keyword=keyword, page=page, session=session, **extra),
        )

    def news(
        self,
        *,
        keyword: str,
        page: int = 1,
        session: str | None = None,
        **extra: Any,
    ) -> APIResponse[Any]:
        return post(
            self._http,
            "/wechat/search/news",
            search_body(keyword=keyword, page=page, session=session, **extra),
        )

    def baike(
        self,
        *,
        keyword: str,
        page: int = 1,
        session: str | None = None,
        **extra: Any,
    ) -> APIResponse[Any]:
        return post(
            self._http,
            "/wechat/search/baike",
            search_body(keyword=keyword, page=page, session=session, **extra),
        )
