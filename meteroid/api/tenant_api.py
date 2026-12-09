# this file is @generated
"""Tenant api API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    Tenant,
    UpdateTenant,
)
from ..serialization import UNSET, Unset, to_json_value
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
)

if t.TYPE_CHECKING:
    pass


class AsyncTenantApi(ApiBaseAsync):
    """Tenant api API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncTenantApiWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncTenantApiWithRawResponse(self)

    async def retrieve(
        self,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Tenant:
        """Get the tenant

        The tenant the credentials act on: its environment, reporting currency and the currencies it
        bills in."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/tenant",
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
        return decode_response(response, Tenant)

    async def update(
        self,
        *,
        available_currencies: list[str] | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Tenant:
        """Update the tenant

        A JSON merge patch: `available_currencies`, replaced whole. A customer in a new currency can
        be created as soon as it is added.

        :param available_currencies: Replaced whole (ISO 4217, at least one). A currency removed is refused to new customers, plans and invoices; what is already in it keeps it."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/tenant",
                json_body=to_json_value(
                    UpdateTenant(
                        available_currencies=available_currencies,
                    ),
                    UpdateTenant,
                ),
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
        return decode_response(response, Tenant)


class AsyncTenantApiWithRawResponse:
    """The methods of :class:`AsyncTenantApi`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncTenantApi) -> None:
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)


class TenantApi(ApiBaseSync):
    """Tenant api API."""

    @property
    def with_raw_response(self) -> TenantApiWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return TenantApiWithRawResponse(self)

    def retrieve(
        self,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Tenant:
        """Get the tenant

        The tenant the credentials act on: its environment, reporting currency and the currencies it
        bills in."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/tenant",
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
        return decode_response(response, Tenant)

    def update(
        self,
        *,
        available_currencies: list[str] | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Tenant:
        """Update the tenant

        A JSON merge patch: `available_currencies`, replaced whole. A customer in a new currency can
        be created as soon as it is added.

        :param available_currencies: Replaced whole (ISO 4217, at least one). A currency removed is refused to new customers, plans and invoices; what is already in it keeps it."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/tenant",
                json_body=to_json_value(
                    UpdateTenant(
                        available_currencies=available_currencies,
                    ),
                    UpdateTenant,
                ),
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
        return decode_response(response, Tenant)


class TenantApiWithRawResponse:
    """The methods of :class:`TenantApi`, returning an :class:`APIResponse`."""

    def __init__(self, resource: TenantApi) -> None:
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
