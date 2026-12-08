# this file is @generated
"""Plans API."""

from __future__ import annotations

import builtins
import functools
import typing as t

from .. import models as _models
from ..models import (
    CreatePlan,
    GetPlanVersion,
    GetPlanVersionLiteral,
    ListingPatch,
    Order,
    OrderLiteral,
    Plan,
    PlanDraft,
    PlanList,
    PlanOfferInput,
    PlanStatus,
    PlanType,
    PlanTypeLiteral,
    PlanVersionList,
    PlanVersionSummary,
    UpdatePlan,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncPlansListPage,
    AsyncPlansListVersionsPage,
    PlansListPage,
    PlansListVersionsPage,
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
from .plans_draft import (
    AsyncPlansDraft,
    AsyncPlansDraftWithRawResponse,
    PlansDraft,
    PlansDraftWithRawResponse,
)
from .plans_entitlements import (
    AsyncPlansEntitlements,
    AsyncPlansEntitlementsWithRawResponse,
    PlansEntitlements,
    PlansEntitlementsWithRawResponse,
)

if t.TYPE_CHECKING:
    from ..models import (
        ListingPatchParam,
        PlanDraftParam,
        PlanOfferInputParam,
    )


class AsyncPlans(ApiBaseAsync):
    """Plans API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncPlansWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncPlansWithRawResponse(self)

    @functools.cached_property
    def draft(self) -> AsyncPlansDraft:
        """The draft API."""
        return AsyncPlansDraft(self._cfg, self._httpx_client)

    @functools.cached_property
    def entitlements(self) -> AsyncPlansEntitlements:
        """The entitlements API."""
        return AsyncPlansEntitlements(self._cfg, self._httpx_client)

    def list(
        self,
        *,
        family: str | None = None,
        status: builtins.list[PlanStatus] | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Plan, AsyncPlansListPage]:
        """List plans

        The tenant's plans newest first unless `order=asc`, paged by cursor, each without its versions
        (read one with `GET /plans/{id_or_code}`). Archived plans are left out unless `status=archived`.

        :param family: Only the plans of this family, by code or id.
        :param status: Only the plans in one of these statuses (repeat the parameter for several); left out, every plan but the archived ones.
        :param include_archived: The archived plans too; refused with `status`, which lists `archived` itself.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> PlanList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/plans",
                    query_params=serialize_query_params(
                        {
                            "family": family,
                            "status": status,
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
            return decode_response(response, PlanList)

        paging = CursorPaging[PlanList, Plan](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(lambda: AsyncPlansListPage._first(fetch, after, paging))

    async def create(
        self,
        *,
        draft: PlanDraft | PlanDraftParam,
        name: str,
        code: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        family: str | None | Unset = UNSET,
        sold_for: str | None | Unset = UNSET,
        type: PlanType | PlanTypeLiteral | str | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Create a plan

        The plan with its first version, a draft, in one transaction. Publish it with
        `POST /api/v2/plans/{id_or_code}/draft/publish`.

        :param code: Unique per tenant, immutable; the name's slug when left out.
        :param description: 4,096 characters at most.
        :param draft: The first version, a draft.
        :param family: The product family, by code or id; the default family when left out.
        :param name: 1 to 255 characters.
        :param sold_for: The resource type its subscriptions are for, by code or id; none: the customer.
        :param type: `standard` when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/plans",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreatePlan(
                        code=code,
                        description=description,
                        draft=draft,
                        family=family,
                        name=name,
                        sold_for=sold_for,
                        type=type,
                    ),
                    CreatePlan,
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
        return decode_response(response, Plan)

    async def retrieve(
        self,
        id_or_code: str,
        *,
        version: GetPlanVersion | GetPlanVersionLiteral | str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Get a plan

        The plan's live fields with one of its versions: the active one by default (the draft of a
        plan never published), `?version=draft`, or `?version=<number>`."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/plans/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                query_params=serialize_query_params(
                    {
                        "version": version,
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
        return decode_response(response, Plan)

    async def update(
        self,
        id_or_code: str,
        *,
        description: str | None | Unset = UNSET,
        listing: ListingPatch | ListingPatchParam | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        offer: PlanOfferInput | PlanOfferInputParam | None | Unset = UNSET,
        sold_for: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Update a plan

        A JSON merge patch of its live fields: name, description, what it is sold for, listing and
        start offer, written together or not at all. Versions are written through the draft, the status by `…/archive` and `…/unarchive`.

        :param description: 4,096 characters at most; `null` clears it.
        :param listing: Merged field by field into the plan's listing.
        :param name: 1 to 255 characters; it cannot be cleared.
        :param offer: Its start offer, on every version at once: its own (`own`, what is left out kept), a catalog offer (`catalog`); `null` removes it.
        :param sold_for: The resource type its subscriptions are for, by code or id; `null`: the customer. A plan sold for a type carries no rows across all resources."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/plans/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdatePlan(
                        description=description,
                        listing=listing,
                        name=name,
                        offer=offer,
                        sold_for=sold_for,
                    ),
                    UpdatePlan,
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
        return decode_response(response, Plan)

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
    ) -> Plan:
        """Archive a plan

        No longer sold, and off the self-serve ladder; its subscriptions keep it.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/plans/{id_or_code}/archive",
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
        return decode_response(response, Plan)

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
    ) -> Plan:
        """Unarchive a plan

        Sold again; it does not return to the self-serve ladder by itself.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/plans/{id_or_code}/unarchive",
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
        return decode_response(response, Plan)

    def list_versions(
        self,
        id_or_code: str,
        *,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[PlanVersionSummary, AsyncPlansListVersionsPage]:
        """List a plan's versions

        Every version of the plan, newest first unless `order=asc`, paged by cursor: the published
        ones and the draft, each without its charges.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first. Send the same one with each page's cursor."""

        async def fetch(page_param: str | None) -> PlanVersionList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/plans/{id_or_code}/versions",
                    path_params={
                        "id_or_code": id_or_code,
                    },
                    query_params=serialize_query_params(
                        {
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
            return decode_response(response, PlanVersionList)

        paging = CursorPaging[PlanVersionList, PlanVersionSummary](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncPlansListVersionsPage._first(fetch, after, paging)
        )


class AsyncPlansWithRawResponse:
    """The methods of :class:`AsyncPlans`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncPlans) -> None:
        self._resource = resource
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)
        self.list_versions = async_to_raw_response_wrapper(resource.list_versions)

    @property
    def draft(self) -> AsyncPlansDraftWithRawResponse:
        """The draft API."""
        return AsyncPlansDraftWithRawResponse(self._resource.draft)

    @property
    def entitlements(self) -> AsyncPlansEntitlementsWithRawResponse:
        """The entitlements API."""
        return AsyncPlansEntitlementsWithRawResponse(self._resource.entitlements)


class Plans(ApiBaseSync):
    """Plans API."""

    @property
    def with_raw_response(self) -> PlansWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return PlansWithRawResponse(self)

    @functools.cached_property
    def draft(self) -> PlansDraft:
        """The draft API."""
        return PlansDraft(self._cfg, self._httpx_client)

    @functools.cached_property
    def entitlements(self) -> PlansEntitlements:
        """The entitlements API."""
        return PlansEntitlements(self._cfg, self._httpx_client)

    def list(
        self,
        *,
        family: str | None = None,
        status: builtins.list[PlanStatus] | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PlansListPage:
        """List plans

        The tenant's plans newest first unless `order=asc`, paged by cursor, each without its versions
        (read one with `GET /plans/{id_or_code}`). Archived plans are left out unless `status=archived`.

        :param family: Only the plans of this family, by code or id.
        :param status: Only the plans in one of these statuses (repeat the parameter for several); left out, every plan but the archived ones.
        :param include_archived: The archived plans too; refused with `status`, which lists `archived` itself.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> PlanList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/plans",
                    query_params=serialize_query_params(
                        {
                            "family": family,
                            "status": status,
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
            return decode_response(response, PlanList)

        paging = CursorPaging[PlanList, Plan](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return PlansListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        draft: PlanDraft | PlanDraftParam,
        name: str,
        code: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        family: str | None | Unset = UNSET,
        sold_for: str | None | Unset = UNSET,
        type: PlanType | PlanTypeLiteral | str | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Create a plan

        The plan with its first version, a draft, in one transaction. Publish it with
        `POST /api/v2/plans/{id_or_code}/draft/publish`.

        :param code: Unique per tenant, immutable; the name's slug when left out.
        :param description: 4,096 characters at most.
        :param draft: The first version, a draft.
        :param family: The product family, by code or id; the default family when left out.
        :param name: 1 to 255 characters.
        :param sold_for: The resource type its subscriptions are for, by code or id; none: the customer.
        :param type: `standard` when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/plans",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreatePlan(
                        code=code,
                        description=description,
                        draft=draft,
                        family=family,
                        name=name,
                        sold_for=sold_for,
                        type=type,
                    ),
                    CreatePlan,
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
        return decode_response(response, Plan)

    def retrieve(
        self,
        id_or_code: str,
        *,
        version: GetPlanVersion | GetPlanVersionLiteral | str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Get a plan

        The plan's live fields with one of its versions: the active one by default (the draft of a
        plan never published), `?version=draft`, or `?version=<number>`."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/plans/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                query_params=serialize_query_params(
                    {
                        "version": version,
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
        return decode_response(response, Plan)

    def update(
        self,
        id_or_code: str,
        *,
        description: str | None | Unset = UNSET,
        listing: ListingPatch | ListingPatchParam | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        offer: PlanOfferInput | PlanOfferInputParam | None | Unset = UNSET,
        sold_for: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Update a plan

        A JSON merge patch of its live fields: name, description, what it is sold for, listing and
        start offer, written together or not at all. Versions are written through the draft, the status by `…/archive` and `…/unarchive`.

        :param description: 4,096 characters at most; `null` clears it.
        :param listing: Merged field by field into the plan's listing.
        :param name: 1 to 255 characters; it cannot be cleared.
        :param offer: Its start offer, on every version at once: its own (`own`, what is left out kept), a catalog offer (`catalog`); `null` removes it.
        :param sold_for: The resource type its subscriptions are for, by code or id; `null`: the customer. A plan sold for a type carries no rows across all resources."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/plans/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdatePlan(
                        description=description,
                        listing=listing,
                        name=name,
                        offer=offer,
                        sold_for=sold_for,
                    ),
                    UpdatePlan,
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
        return decode_response(response, Plan)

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
    ) -> Plan:
        """Archive a plan

        No longer sold, and off the self-serve ladder; its subscriptions keep it.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/plans/{id_or_code}/archive",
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
        return decode_response(response, Plan)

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
    ) -> Plan:
        """Unarchive a plan

        Sold again; it does not return to the self-serve ladder by itself.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/plans/{id_or_code}/unarchive",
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
        return decode_response(response, Plan)

    def list_versions(
        self,
        id_or_code: str,
        *,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PlansListVersionsPage:
        """List a plan's versions

        Every version of the plan, newest first unless `order=asc`, paged by cursor: the published
        ones and the draft, each without its charges.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first. Send the same one with each page's cursor."""

        def fetch(page_param: str | None) -> PlanVersionList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/plans/{id_or_code}/versions",
                    path_params={
                        "id_or_code": id_or_code,
                    },
                    query_params=serialize_query_params(
                        {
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
            return decode_response(response, PlanVersionList)

        paging = CursorPaging[PlanVersionList, PlanVersionSummary](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return PlansListVersionsPage._first(fetch, after, paging)


class PlansWithRawResponse:
    """The methods of :class:`Plans`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Plans) -> None:
        self._resource = resource
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
        self.list_versions = to_raw_response_wrapper(resource.list_versions)

    @property
    def draft(self) -> PlansDraftWithRawResponse:
        """The draft API."""
        return PlansDraftWithRawResponse(self._resource.draft)

    @property
    def entitlements(self) -> PlansEntitlementsWithRawResponse:
        """The entitlements API."""
        return PlansEntitlementsWithRawResponse(self._resource.entitlements)
