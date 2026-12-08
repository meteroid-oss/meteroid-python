# this file is @generated
"""Plans entitlements API."""

from __future__ import annotations

import builtins
import typing as t
from datetime import datetime

from .. import models as _models
from ..models import (
    CreatePlanEntitlement,
    Entitlement,
    EntitlementValue,
    LevelKind,
    LevelKindLiteral,
    Order,
    OrderLiteral,
    PlanEntitlementList,
    Policy,
    UpdatePlanEntitlement,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncPlansEntitlementsListPage,
    PlansEntitlementsListPage,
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
        EntitlementValueParam,
        PolicyParam,
    )


class AsyncPlansEntitlements(ApiBaseAsync):
    """Plans entitlements API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncPlansEntitlementsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncPlansEntitlementsWithRawResponse(self)

    def list(
        self,
        id_or_code: str,
        *,
        feature: str | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Entitlement, AsyncPlansEntitlementsListPage]:
        """List a plan's entitlements for all versions

        The open rows of the plan itself, which apply to every version, newest first unless
        `order=asc`. A version's own rows read in the version (`GET /plans/{id_or_code}`).

        :param feature: Only the rows of this feature (code or id).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> PlanEntitlementList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/plans/{id_or_code}/entitlements",
                    path_params={
                        "id_or_code": id_or_code,
                    },
                    query_params=serialize_query_params(
                        {
                            "feature": feature,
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
            return decode_response(response, PlanEntitlementList)

        paging = CursorPaging[PlanEntitlementList, Entitlement](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncPlansEntitlementsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        id_or_code: str,
        *,
        feature: str,
        value: EntitlementValue | EntitlementValueParam,
        condition: dict[str, builtins.list[str]] | None | Unset = UNSET,
        level: LevelKind | LevelKindLiteral | str | None | Unset = UNSET,
        policy: Policy | PolicyParam | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        resource_type: str | None | Unset = UNSET,
        valid_from: datetime | None | Unset = UNSET,
        valid_until: datetime | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Entitlement:
        """Create a plan's entitlement for all versions

        A row of the plan itself: it applies at once to every version, published ones included, and
        to the subscriptions on them, without a new version. A version's own row of the feature wins
        over it.

        :param feature: The feature, by code or id.
        :param level: Left out, the feature's level: per resource of its `applies_per`, else the customer. An on/off feature takes none.
        :param policy: A limit's own policy, in place of the feature's.
        :param resource_type: With `level: resource_type`: the type, by code or id.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/plans/{id_or_code}/entitlements",
                path_params={
                    "id_or_code": id_or_code,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreatePlanEntitlement(
                        condition=condition,
                        feature=feature,
                        level=level,
                        policy=policy,
                        reason=reason,
                        resource_type=resource_type,
                        valid_from=valid_from,
                        valid_until=valid_until,
                        value=value,
                    ),
                    CreatePlanEntitlement,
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
        return decode_response(response, Entitlement)

    async def retrieve(
        self,
        id_or_code: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Entitlement:
        """Get a plan's entitlement for all versions

        One of the plan's open rows, by id; a revoked one is `404`, its history kept
        (`GET /entitlements/{id}/history`)."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/plans/{id_or_code}/entitlements/{id}",
                path_params={
                    "id_or_code": id_or_code,
                    "id": id,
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
        return decode_response(response, Entitlement)

    async def delete(
        self,
        id_or_code: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Revoke a plan's entitlement for all versions

        The row stops applying now, on every version; its history is kept
        (`GET /entitlements/{id}/history`). Revoking it again answers `204` too."""
        await self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/plans/{id_or_code}/entitlements/{id}",
                path_params={
                    "id_or_code": id_or_code,
                    "id": id,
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

    async def update(
        self,
        id_or_code: str,
        id: str,
        *,
        condition: dict[str, builtins.list[str]] | None | Unset = UNSET,
        policy: Policy | PolicyParam | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        valid_from: datetime | None | Unset = UNSET,
        valid_until: datetime | None | Unset = UNSET,
        value: EntitlementValue | EntitlementValueParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Entitlement:
        """Update a plan's entitlement for all versions

        A merge patch: the row is revoked and its successor written under the same id, its history
        kept. A concurrent edit of the same row is `409`: read it again."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/plans/{id_or_code}/entitlements/{id}",
                path_params={
                    "id_or_code": id_or_code,
                    "id": id,
                },
                json_body=to_json_value(
                    UpdatePlanEntitlement(
                        condition=condition,
                        policy=policy,
                        reason=reason,
                        valid_from=valid_from,
                        valid_until=valid_until,
                        value=value,
                    ),
                    UpdatePlanEntitlement,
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
        return decode_response(response, Entitlement)


class AsyncPlansEntitlementsWithRawResponse:
    """The methods of :class:`AsyncPlansEntitlements`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncPlansEntitlements) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.delete = async_to_raw_response_wrapper(resource.delete)
        self.update = async_to_raw_response_wrapper(resource.update)


class PlansEntitlements(ApiBaseSync):
    """Plans entitlements API."""

    @property
    def with_raw_response(self) -> PlansEntitlementsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return PlansEntitlementsWithRawResponse(self)

    def list(
        self,
        id_or_code: str,
        *,
        feature: str | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PlansEntitlementsListPage:
        """List a plan's entitlements for all versions

        The open rows of the plan itself, which apply to every version, newest first unless
        `order=asc`. A version's own rows read in the version (`GET /plans/{id_or_code}`).

        :param feature: Only the rows of this feature (code or id).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> PlanEntitlementList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/plans/{id_or_code}/entitlements",
                    path_params={
                        "id_or_code": id_or_code,
                    },
                    query_params=serialize_query_params(
                        {
                            "feature": feature,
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
            return decode_response(response, PlanEntitlementList)

        paging = CursorPaging[PlanEntitlementList, Entitlement](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return PlansEntitlementsListPage._first(fetch, after, paging)

    def create(
        self,
        id_or_code: str,
        *,
        feature: str,
        value: EntitlementValue | EntitlementValueParam,
        condition: dict[str, builtins.list[str]] | None | Unset = UNSET,
        level: LevelKind | LevelKindLiteral | str | None | Unset = UNSET,
        policy: Policy | PolicyParam | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        resource_type: str | None | Unset = UNSET,
        valid_from: datetime | None | Unset = UNSET,
        valid_until: datetime | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Entitlement:
        """Create a plan's entitlement for all versions

        A row of the plan itself: it applies at once to every version, published ones included, and
        to the subscriptions on them, without a new version. A version's own row of the feature wins
        over it.

        :param feature: The feature, by code or id.
        :param level: Left out, the feature's level: per resource of its `applies_per`, else the customer. An on/off feature takes none.
        :param policy: A limit's own policy, in place of the feature's.
        :param resource_type: With `level: resource_type`: the type, by code or id.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/plans/{id_or_code}/entitlements",
                path_params={
                    "id_or_code": id_or_code,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreatePlanEntitlement(
                        condition=condition,
                        feature=feature,
                        level=level,
                        policy=policy,
                        reason=reason,
                        resource_type=resource_type,
                        valid_from=valid_from,
                        valid_until=valid_until,
                        value=value,
                    ),
                    CreatePlanEntitlement,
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
        return decode_response(response, Entitlement)

    def retrieve(
        self,
        id_or_code: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Entitlement:
        """Get a plan's entitlement for all versions

        One of the plan's open rows, by id; a revoked one is `404`, its history kept
        (`GET /entitlements/{id}/history`)."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/plans/{id_or_code}/entitlements/{id}",
                path_params={
                    "id_or_code": id_or_code,
                    "id": id,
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
        return decode_response(response, Entitlement)

    def delete(
        self,
        id_or_code: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Revoke a plan's entitlement for all versions

        The row stops applying now, on every version; its history is kept
        (`GET /entitlements/{id}/history`). Revoking it again answers `204` too."""
        self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/plans/{id_or_code}/entitlements/{id}",
                path_params={
                    "id_or_code": id_or_code,
                    "id": id,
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

    def update(
        self,
        id_or_code: str,
        id: str,
        *,
        condition: dict[str, builtins.list[str]] | None | Unset = UNSET,
        policy: Policy | PolicyParam | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        valid_from: datetime | None | Unset = UNSET,
        valid_until: datetime | None | Unset = UNSET,
        value: EntitlementValue | EntitlementValueParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Entitlement:
        """Update a plan's entitlement for all versions

        A merge patch: the row is revoked and its successor written under the same id, its history
        kept. A concurrent edit of the same row is `409`: read it again."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/plans/{id_or_code}/entitlements/{id}",
                path_params={
                    "id_or_code": id_or_code,
                    "id": id,
                },
                json_body=to_json_value(
                    UpdatePlanEntitlement(
                        condition=condition,
                        policy=policy,
                        reason=reason,
                        valid_from=valid_from,
                        valid_until=valid_until,
                        value=value,
                    ),
                    UpdatePlanEntitlement,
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
        return decode_response(response, Entitlement)


class PlansEntitlementsWithRawResponse:
    """The methods of :class:`PlansEntitlements`, returning an :class:`APIResponse`."""

    def __init__(self, resource: PlansEntitlements) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.delete = to_raw_response_wrapper(resource.delete)
        self.update = to_raw_response_wrapper(resource.update)
