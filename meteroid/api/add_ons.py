# this file is @generated
"""Add ons API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    AddOn,
    AddOnList,
    Charge,
    ChargePrice,
    CreateAddOn,
    EntitlementInput,
    Order,
    OrderLiteral,
    UpdateAddOn,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AddOnsListPage,
    AsyncAddOnsListPage,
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
    from ..models import (
        ChargeParam,
        ChargePriceParam,
        EntitlementInputParam,
    )


class AsyncAddOns(ApiBaseAsync):
    """Add ons API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncAddOnsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncAddOnsWithRawResponse(self)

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
    ) -> AsyncPaginator[AddOn, AsyncAddOnsListPage]:
        """List add-ons

        The tenant's add-ons newest first unless `order=asc`, paged by cursor, each with its charge and
        what it grants. Archived ones are left out unless `include_archived`.

        :param include_archived: Archived add-ons too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> AddOnList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/add-ons",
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
            return decode_response(response, AddOnList)

        paging = CursorPaging[AddOnList, AddOn](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(lambda: AsyncAddOnsListPage._first(fetch, after, paging))

    async def create(
        self,
        *,
        charge: Charge | ChargeParam,
        name: str,
        code: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        entitlements: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None = None,
        max_instances: int | None | Unset = UNSET,
        self_serviceable: bool | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AddOn:
        """Create an add-on

        A priced charge of an existing product, sold beside plans whose versions offer it. Its
        prices are per currency and cadence, each `*` (an add-on has no options); a charge without a
        quantity, a preset or a price is refused.

        :param charge: A priced charge (a quantity or a preset, and a price at least): one price per currency and cadence, each `*`. How it bills never changes once created.
        :param code: Unique per tenant, immutable; the name's slug when left out.
        :param description: 4,096 characters at most.
        :param entitlements: Its rows; `add` by default when it is bought several times or per seat, else `raise_to`.
        :param max_instances: How many a subscription may hold, 1 or more; none: no limit. One charging per seat is held once.
        :param name: 1 to 255 characters.
        :param self_serviceable: Customers may add it themselves (portal, checkout); `false` when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/add-ons",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateAddOn(
                        charge=charge,
                        code=code,
                        description=description,
                        entitlements=entitlements,
                        max_instances=max_instances,
                        name=name,
                        self_serviceable=self_serviceable,
                    ),
                    CreateAddOn,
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
        return decode_response(response, AddOn)

    async def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AddOn:
        """Get an add-on

        By id or code, archived or not, with its charge and what it grants."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/add-ons/{id_or_code}",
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
        return decode_response(response, AddOn)

    async def update(
        self,
        id_or_code: str,
        *,
        description: str | None | Unset = UNSET,
        entitlements: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None
        | Unset = UNSET,
        max_instances: int | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        prices: t.Sequence[ChargePrice | ChargePriceParam] | None | Unset = UNSET,
        self_serviceable: bool | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AddOn:
        """Update an add-on

        A JSON merge patch of its live fields; `prices` replaces every price of its charge. How the
        charge bills its product is fixed once created.

        :param description: 4,096 characters at most; `null` clears it.
        :param entitlements: Replaces its rows: one sent the same keeps its id and history, one changed is succeeded, one left out is revoked; `[]` revokes them all.
        :param max_instances: How many a subscription may hold, 1 or more; `null`: no limit.
        :param name: 1 to 255 characters; it cannot be cleared.
        :param prices: Replaces every price of the charge: one per currency and cadence, each `*`. Prices billing the add-on another way than it bills are refused (`not_expressible`).
        :param self_serviceable: Customers may add it themselves (portal, checkout)."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/add-ons/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateAddOn(
                        description=description,
                        entitlements=entitlements,
                        max_instances=max_instances,
                        name=name,
                        prices=prices,
                        self_serviceable=self_serviceable,
                    ),
                    UpdateAddOn,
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
        return decode_response(response, AddOn)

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
    ) -> AddOn:
        """Archive an add-on

        No longer sold; the subscriptions holding it keep it.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/add-ons/{id_or_code}/archive",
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
        return decode_response(response, AddOn)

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
    ) -> AddOn:
        """Unarchive an add-on

        Sold again. Unarchiving a live add-on changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/add-ons/{id_or_code}/unarchive",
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
        return decode_response(response, AddOn)


class AsyncAddOnsWithRawResponse:
    """The methods of :class:`AsyncAddOns`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncAddOns) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class AddOns(ApiBaseSync):
    """Add ons API."""

    @property
    def with_raw_response(self) -> AddOnsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AddOnsWithRawResponse(self)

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
    ) -> AddOnsListPage:
        """List add-ons

        The tenant's add-ons newest first unless `order=asc`, paged by cursor, each with its charge and
        what it grants. Archived ones are left out unless `include_archived`.

        :param include_archived: Archived add-ons too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> AddOnList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/add-ons",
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
            return decode_response(response, AddOnList)

        paging = CursorPaging[AddOnList, AddOn](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AddOnsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        charge: Charge | ChargeParam,
        name: str,
        code: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        entitlements: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None = None,
        max_instances: int | None | Unset = UNSET,
        self_serviceable: bool | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AddOn:
        """Create an add-on

        A priced charge of an existing product, sold beside plans whose versions offer it. Its
        prices are per currency and cadence, each `*` (an add-on has no options); a charge without a
        quantity, a preset or a price is refused.

        :param charge: A priced charge (a quantity or a preset, and a price at least): one price per currency and cadence, each `*`. How it bills never changes once created.
        :param code: Unique per tenant, immutable; the name's slug when left out.
        :param description: 4,096 characters at most.
        :param entitlements: Its rows; `add` by default when it is bought several times or per seat, else `raise_to`.
        :param max_instances: How many a subscription may hold, 1 or more; none: no limit. One charging per seat is held once.
        :param name: 1 to 255 characters.
        :param self_serviceable: Customers may add it themselves (portal, checkout); `false` when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/add-ons",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateAddOn(
                        charge=charge,
                        code=code,
                        description=description,
                        entitlements=entitlements,
                        max_instances=max_instances,
                        name=name,
                        self_serviceable=self_serviceable,
                    ),
                    CreateAddOn,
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
        return decode_response(response, AddOn)

    def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AddOn:
        """Get an add-on

        By id or code, archived or not, with its charge and what it grants."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/add-ons/{id_or_code}",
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
        return decode_response(response, AddOn)

    def update(
        self,
        id_or_code: str,
        *,
        description: str | None | Unset = UNSET,
        entitlements: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None
        | Unset = UNSET,
        max_instances: int | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        prices: t.Sequence[ChargePrice | ChargePriceParam] | None | Unset = UNSET,
        self_serviceable: bool | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AddOn:
        """Update an add-on

        A JSON merge patch of its live fields; `prices` replaces every price of its charge. How the
        charge bills its product is fixed once created.

        :param description: 4,096 characters at most; `null` clears it.
        :param entitlements: Replaces its rows: one sent the same keeps its id and history, one changed is succeeded, one left out is revoked; `[]` revokes them all.
        :param max_instances: How many a subscription may hold, 1 or more; `null`: no limit.
        :param name: 1 to 255 characters; it cannot be cleared.
        :param prices: Replaces every price of the charge: one per currency and cadence, each `*`. Prices billing the add-on another way than it bills are refused (`not_expressible`).
        :param self_serviceable: Customers may add it themselves (portal, checkout)."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/add-ons/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateAddOn(
                        description=description,
                        entitlements=entitlements,
                        max_instances=max_instances,
                        name=name,
                        prices=prices,
                        self_serviceable=self_serviceable,
                    ),
                    UpdateAddOn,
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
        return decode_response(response, AddOn)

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
    ) -> AddOn:
        """Archive an add-on

        No longer sold; the subscriptions holding it keep it.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/add-ons/{id_or_code}/archive",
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
        return decode_response(response, AddOn)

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
    ) -> AddOn:
        """Unarchive an add-on

        Sold again. Unarchiving a live add-on changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/add-ons/{id_or_code}/unarchive",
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
        return decode_response(response, AddOn)


class AddOnsWithRawResponse:
    """The methods of :class:`AddOns`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AddOns) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
