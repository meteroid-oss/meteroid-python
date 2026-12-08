# this file is @generated
"""Entitlements overrides API."""

from __future__ import annotations

import builtins
import typing as t
from datetime import datetime

from .. import models as _models
from ..models import (
    CreateEntitlementOverride,
    Entitlement,
    EntitlementEffect,
    EntitlementEffectLiteral,
    EntitlementOverrideList,
    EntitlementValue,
    LevelKind,
    LevelKindLiteral,
    Order,
    OrderLiteral,
    Policy,
    ResourceName,
    UpdateEntitlementOverride,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncEntitlementsOverridesListPage,
    EntitlementsOverridesListPage,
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
        ResourceNameParam,
    )


class AsyncEntitlementsOverrides(ApiBaseAsync):
    """Entitlements overrides API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncEntitlementsOverridesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncEntitlementsOverridesWithRawResponse(self)

    def list(
        self,
        id_or_external_id: str,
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
    ) -> AsyncPaginator[Entitlement, AsyncEntitlementsOverridesListPage]:
        """List a customer's overrides

        The open rows on the customer and on its stored resources, newest first unless `order=asc`.

        :param feature: Only the rows of this feature (code or id).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> EntitlementOverrideList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/entitlement-overrides",
                    path_params={
                        "id_or_external_id": id_or_external_id,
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
            return decode_response(response, EntitlementOverrideList)

        paging = CursorPaging[EntitlementOverrideList, Entitlement](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncEntitlementsOverridesListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        id_or_external_id: str,
        *,
        feature: str,
        value: EntitlementValue | EntitlementValueParam,
        condition: dict[str, builtins.list[str]] | None | Unset = UNSET,
        effect: EntitlementEffect
        | EntitlementEffectLiteral
        | str
        | None
        | Unset = UNSET,
        level: LevelKind | LevelKindLiteral | str | None | Unset = UNSET,
        policy: Policy | PolicyParam | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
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
        """Create a customer's override

        A row on the customer, or with `resource` for one of its stored resources only. `effect` is
        `raise_to` by default: the customer gets at least this value, and a plan granting more still
        wins. `set` replaces what the plans give; `cap_at` limits it.

        :param effect: `raise_to` (the default), `set` or `cap_at`. A text, json or unordered select value takes `set` only.
        :param feature: The feature, by code or id.
        :param level: Left out, the feature's level: per resource of its `applies_per`, else the customer. An on/off feature takes none: the override applies to each resource.
        :param policy: A limit's `set` override only: its own policy, in place of the feature's.
        :param resource: A stored resource of the customer, `{"id": …}` or `{"type": …, "key": …}`: the override applies to it alone.
        :param resource_type: With `level: resource_type`: the type, by code or id.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/entitlement-overrides",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateEntitlementOverride(
                        condition=condition,
                        effect=effect,
                        feature=feature,
                        level=level,
                        policy=policy,
                        reason=reason,
                        resource=resource,
                        resource_type=resource_type,
                        valid_from=valid_from,
                        valid_until=valid_until,
                        value=value,
                    ),
                    CreateEntitlementOverride,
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
        id_or_external_id: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Entitlement:
        """Get a customer's override

        One of the customer's open override rows, by id; a revoked one is `404`, its history kept
        (`GET /entitlements/{id}/history`)."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/entitlement-overrides/{id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        id_or_external_id: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Revoke a customer's override

        The row stops applying now; its history is kept (`GET /entitlements/{id}/history`).
        Revoking it again answers `204` too."""
        await self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/customers/{id_or_external_id}/entitlement-overrides/{id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        id_or_external_id: str,
        id: str,
        *,
        condition: dict[str, builtins.list[str]] | None | Unset = UNSET,
        effect: EntitlementEffect
        | EntitlementEffectLiteral
        | str
        | None
        | Unset = UNSET,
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
        """Update a customer's override

        A merge patch: the row is revoked and its successor written under the same id, its history
        kept. A concurrent edit of the same row is `409`: read it again."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/customers/{id_or_external_id}/entitlement-overrides/{id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateEntitlementOverride(
                        condition=condition,
                        effect=effect,
                        policy=policy,
                        reason=reason,
                        valid_from=valid_from,
                        valid_until=valid_until,
                        value=value,
                    ),
                    UpdateEntitlementOverride,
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


class AsyncEntitlementsOverridesWithRawResponse:
    """The methods of :class:`AsyncEntitlementsOverrides`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncEntitlementsOverrides) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.delete = async_to_raw_response_wrapper(resource.delete)
        self.update = async_to_raw_response_wrapper(resource.update)


class EntitlementsOverrides(ApiBaseSync):
    """Entitlements overrides API."""

    @property
    def with_raw_response(self) -> EntitlementsOverridesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return EntitlementsOverridesWithRawResponse(self)

    def list(
        self,
        id_or_external_id: str,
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
    ) -> EntitlementsOverridesListPage:
        """List a customer's overrides

        The open rows on the customer and on its stored resources, newest first unless `order=asc`.

        :param feature: Only the rows of this feature (code or id).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> EntitlementOverrideList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/entitlement-overrides",
                    path_params={
                        "id_or_external_id": id_or_external_id,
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
            return decode_response(response, EntitlementOverrideList)

        paging = CursorPaging[EntitlementOverrideList, Entitlement](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return EntitlementsOverridesListPage._first(fetch, after, paging)

    def create(
        self,
        id_or_external_id: str,
        *,
        feature: str,
        value: EntitlementValue | EntitlementValueParam,
        condition: dict[str, builtins.list[str]] | None | Unset = UNSET,
        effect: EntitlementEffect
        | EntitlementEffectLiteral
        | str
        | None
        | Unset = UNSET,
        level: LevelKind | LevelKindLiteral | str | None | Unset = UNSET,
        policy: Policy | PolicyParam | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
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
        """Create a customer's override

        A row on the customer, or with `resource` for one of its stored resources only. `effect` is
        `raise_to` by default: the customer gets at least this value, and a plan granting more still
        wins. `set` replaces what the plans give; `cap_at` limits it.

        :param effect: `raise_to` (the default), `set` or `cap_at`. A text, json or unordered select value takes `set` only.
        :param feature: The feature, by code or id.
        :param level: Left out, the feature's level: per resource of its `applies_per`, else the customer. An on/off feature takes none: the override applies to each resource.
        :param policy: A limit's `set` override only: its own policy, in place of the feature's.
        :param resource: A stored resource of the customer, `{"id": …}` or `{"type": …, "key": …}`: the override applies to it alone.
        :param resource_type: With `level: resource_type`: the type, by code or id.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/entitlement-overrides",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateEntitlementOverride(
                        condition=condition,
                        effect=effect,
                        feature=feature,
                        level=level,
                        policy=policy,
                        reason=reason,
                        resource=resource,
                        resource_type=resource_type,
                        valid_from=valid_from,
                        valid_until=valid_until,
                        value=value,
                    ),
                    CreateEntitlementOverride,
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
        id_or_external_id: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Entitlement:
        """Get a customer's override

        One of the customer's open override rows, by id; a revoked one is `404`, its history kept
        (`GET /entitlements/{id}/history`)."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/entitlement-overrides/{id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        id_or_external_id: str,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Revoke a customer's override

        The row stops applying now; its history is kept (`GET /entitlements/{id}/history`).
        Revoking it again answers `204` too."""
        self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/customers/{id_or_external_id}/entitlement-overrides/{id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        id_or_external_id: str,
        id: str,
        *,
        condition: dict[str, builtins.list[str]] | None | Unset = UNSET,
        effect: EntitlementEffect
        | EntitlementEffectLiteral
        | str
        | None
        | Unset = UNSET,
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
        """Update a customer's override

        A merge patch: the row is revoked and its successor written under the same id, its history
        kept. A concurrent edit of the same row is `409`: read it again."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/customers/{id_or_external_id}/entitlement-overrides/{id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateEntitlementOverride(
                        condition=condition,
                        effect=effect,
                        policy=policy,
                        reason=reason,
                        valid_from=valid_from,
                        valid_until=valid_until,
                        value=value,
                    ),
                    UpdateEntitlementOverride,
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


class EntitlementsOverridesWithRawResponse:
    """The methods of :class:`EntitlementsOverrides`, returning an :class:`APIResponse`."""

    def __init__(self, resource: EntitlementsOverrides) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.delete = to_raw_response_wrapper(resource.delete)
        self.update = to_raw_response_wrapper(resource.update)
