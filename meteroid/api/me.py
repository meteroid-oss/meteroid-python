# this file is @generated
"""Me API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    Caller,
)
from ..serialization import UNSET, Unset
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
)


class AsyncMe(ApiBaseAsync):
    """Me API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncMeWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncMeWithRawResponse(self)

    async def retrieve(
        self,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Caller:
        """Get the calling credentials

        What the key of the request is: its tenant (environment and currency), its organization and
        the key itself (never its secret), and the instance serving it (edition and license). A first
        call to check a key works; a restricted key reads it too."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/me",
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, Caller)


class AsyncMeWithRawResponse:
    """The methods of :class:`AsyncMe`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncMe) -> None:
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)


class Me(ApiBaseSync):
    """Me API."""

    @property
    def with_raw_response(self) -> MeWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return MeWithRawResponse(self)

    def retrieve(
        self,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Caller:
        """Get the calling credentials

        What the key of the request is: its tenant (environment and currency), its organization and
        the key itself (never its secret), and the instance serving it (edition and license). A first
        call to check a key works; a restricted key reads it too."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/me",
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, Caller)


class MeWithRawResponse:
    """The methods of :class:`Me`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Me) -> None:
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
