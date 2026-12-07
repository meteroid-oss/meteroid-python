# this file is @generated
"""Managed quantities API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    CreateManagedQuantity,
    ManagedQuantity,
    ManagedQuantityList,
    OnDecrease,
    OnDecreaseLiteral,
    OnIncrease,
    OnIncreaseLiteral,
    Order,
    OrderLiteral,
    UpdateManagedQuantity,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncManagedQuantitiesListPage,
    ManagedQuantitiesListPage,
)
from ._pagination import (
    AsyncPaginator,
    CursorPaging,
)
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
    header_value,
    serialize_query_params,
)

if t.TYPE_CHECKING:
    pass


class AsyncManagedQuantities(ApiBaseAsync):
    """Managed quantities API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncManagedQuantitiesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncManagedQuantitiesWithRawResponse(self)

    def list(
        self,
        *,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[ManagedQuantity, AsyncManagedQuantitiesListPage]:
        """List managed quantities

        The tenant's managed quantities newest first unless `order=asc`, paged by cursor. Archived ones
        are left out unless `include_archived`.

        :param include_archived: Archived quantities too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> ManagedQuantityList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/managed-quantities",
                    query_params=serialize_query_params(
                        {
                            "include_archived": include_archived,
                            "limit": limit,
                            "after": page_param,
                            "order": order,
                        },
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
            return decode_response(response, ManagedQuantityList)

        paging = CursorPaging[ManagedQuantityList, ManagedQuantity](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncManagedQuantitiesListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        code: str,
        name: str,
        on_decrease: OnDecrease | OnDecreaseLiteral | str | None = None,
        on_increase: OnIncrease | OnIncreaseLiteral | str | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ManagedQuantity:
        """Create a managed quantity

        A count charges can bill per unit of (seats), its code chosen: charges and subscriptions name
        it by it. Each subscription sets its own starting count.

        :param code: Lowercase letters, digits, `_` and `-`, 64 at most; unique per tenant, immutable.
        :param name: 1 to 255 characters.
        :param on_decrease: `at_period_end` when left out.
        :param on_increase: `immediately` when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/managed-quantities",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateManagedQuantity(
                        code=code,
                        name=name,
                        on_decrease=on_decrease,
                        on_increase=on_increase,
                    ),
                    CreateManagedQuantity,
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
        return decode_response(response, ManagedQuantity)

    async def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ManagedQuantity:
        """Get a managed quantity

        By id or code, archived or not."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/managed-quantities/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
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
        return decode_response(response, ManagedQuantity)

    async def update(
        self,
        id_or_code: str,
        *,
        name: str | None | Unset = UNSET,
        on_decrease: OnDecrease | OnDecreaseLiteral | str | None | Unset = UNSET,
        on_increase: OnIncrease | OnIncreaseLiteral | str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ManagedQuantity:
        """Update a managed quantity

        A JSON merge patch of its name and when changes take effect; the code never changes. A new
        `on_increase` or `on_decrease` applies to every subscription counting it, from its next
        change.

        :param name: 1 to 255 characters.
        :param on_decrease: Applies to the changes made from then on.
        :param on_increase: Applies to the changes made from then on."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/managed-quantities/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateManagedQuantity(
                        name=name,
                        on_decrease=on_decrease,
                        on_increase=on_increase,
                    ),
                    UpdateManagedQuantity,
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
        return decode_response(response, ManagedQuantity)

    async def archive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ManagedQuantity:
        """Archive a managed quantity

        Off the catalog for new charges (a plan draft, an add-on or a subscription's own charge
        naming it is refused); the plans and subscriptions counting it keep billing, and a
        subscription's count of it can still change.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/managed-quantities/{id_or_code}/archive",
                path_params={
                    "id_or_code": id_or_code,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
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
        return decode_response(response, ManagedQuantity)

    async def unarchive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ManagedQuantity:
        """Unarchive a managed quantity

        New charges may count it again. Unarchiving a live quantity changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/managed-quantities/{id_or_code}/unarchive",
                path_params={
                    "id_or_code": id_or_code,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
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
        return decode_response(response, ManagedQuantity)


class AsyncManagedQuantitiesWithRawResponse:
    """The methods of :class:`AsyncManagedQuantities`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncManagedQuantities) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class ManagedQuantities(ApiBaseSync):
    """Managed quantities API."""

    @property
    def with_raw_response(self) -> ManagedQuantitiesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return ManagedQuantitiesWithRawResponse(self)

    def list(
        self,
        *,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ManagedQuantitiesListPage:
        """List managed quantities

        The tenant's managed quantities newest first unless `order=asc`, paged by cursor. Archived ones
        are left out unless `include_archived`.

        :param include_archived: Archived quantities too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> ManagedQuantityList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/managed-quantities",
                    query_params=serialize_query_params(
                        {
                            "include_archived": include_archived,
                            "limit": limit,
                            "after": page_param,
                            "order": order,
                        },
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
            return decode_response(response, ManagedQuantityList)

        paging = CursorPaging[ManagedQuantityList, ManagedQuantity](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return ManagedQuantitiesListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        code: str,
        name: str,
        on_decrease: OnDecrease | OnDecreaseLiteral | str | None = None,
        on_increase: OnIncrease | OnIncreaseLiteral | str | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ManagedQuantity:
        """Create a managed quantity

        A count charges can bill per unit of (seats), its code chosen: charges and subscriptions name
        it by it. Each subscription sets its own starting count.

        :param code: Lowercase letters, digits, `_` and `-`, 64 at most; unique per tenant, immutable.
        :param name: 1 to 255 characters.
        :param on_decrease: `at_period_end` when left out.
        :param on_increase: `immediately` when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/managed-quantities",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateManagedQuantity(
                        code=code,
                        name=name,
                        on_decrease=on_decrease,
                        on_increase=on_increase,
                    ),
                    CreateManagedQuantity,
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
        return decode_response(response, ManagedQuantity)

    def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ManagedQuantity:
        """Get a managed quantity

        By id or code, archived or not."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/managed-quantities/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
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
        return decode_response(response, ManagedQuantity)

    def update(
        self,
        id_or_code: str,
        *,
        name: str | None | Unset = UNSET,
        on_decrease: OnDecrease | OnDecreaseLiteral | str | None | Unset = UNSET,
        on_increase: OnIncrease | OnIncreaseLiteral | str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ManagedQuantity:
        """Update a managed quantity

        A JSON merge patch of its name and when changes take effect; the code never changes. A new
        `on_increase` or `on_decrease` applies to every subscription counting it, from its next
        change.

        :param name: 1 to 255 characters.
        :param on_decrease: Applies to the changes made from then on.
        :param on_increase: Applies to the changes made from then on."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/managed-quantities/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateManagedQuantity(
                        name=name,
                        on_decrease=on_decrease,
                        on_increase=on_increase,
                    ),
                    UpdateManagedQuantity,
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
        return decode_response(response, ManagedQuantity)

    def archive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ManagedQuantity:
        """Archive a managed quantity

        Off the catalog for new charges (a plan draft, an add-on or a subscription's own charge
        naming it is refused); the plans and subscriptions counting it keep billing, and a
        subscription's count of it can still change.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/managed-quantities/{id_or_code}/archive",
                path_params={
                    "id_or_code": id_or_code,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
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
        return decode_response(response, ManagedQuantity)

    def unarchive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ManagedQuantity:
        """Unarchive a managed quantity

        New charges may count it again. Unarchiving a live quantity changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/managed-quantities/{id_or_code}/unarchive",
                path_params={
                    "id_or_code": id_or_code,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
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
        return decode_response(response, ManagedQuantity)


class ManagedQuantitiesWithRawResponse:
    """The methods of :class:`ManagedQuantities`, returning an :class:`APIResponse`."""

    def __init__(self, resource: ManagedQuantities) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
