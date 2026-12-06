# this file is @generated
"""Entitlements API."""

from __future__ import annotations

import functools
import typing as t
from datetime import datetime
from decimal import Decimal

from .. import models as _models
from ..models import (
    AppCount,
    CheckEntitlement,
    CustomerEntitlementRead,
    Entitlement,
    EntitlementCheck,
    EntitlementHistory,
    EntitlementSnapshot,
    ReportUsage,
    ResourceName,
    SubscriptionEntitlementList,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncEntitlementsListHistoryPage,
    EntitlementsListHistoryPage,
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
from .entitlements_overrides import (
    AsyncEntitlementsOverrides,
    AsyncEntitlementsOverridesWithRawResponse,
    EntitlementsOverrides,
    EntitlementsOverridesWithRawResponse,
)

if t.TYPE_CHECKING:
    from ..models import (
        ResourceNameParam,
    )


class AsyncEntitlements(ApiBaseAsync):
    """Entitlements API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncEntitlementsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncEntitlementsWithRawResponse(self)

    @functools.cached_property
    def overrides(self) -> AsyncEntitlementsOverrides:
        """The overrides API."""
        return AsyncEntitlementsOverrides(self._cfg, self._httpx_client)

    async def list_for_customer(
        self,
        id_or_external_id: str,
        *,
        resource: str | None = None,
        resource_type: str | None = None,
        resource_key: str | None = None,
        attributes: dict[str, str] | None = None,
        if_none_match: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EntitlementSnapshot:
        """List what a customer may use

        Every feature, for the customer and for the resource named by `resource` (a stored
        resource's id) or `resource[type]` and `resource[key]`. The `ETag` changes with values, not
        usage: send it as `If-None-Match` for a `304`. Usage that cannot be read leaves out `used`,
        with the warning `usage_unavailable`.

        :param resource: A stored resource of the customer, by id
        :param resource_type: With `resource[key]`: a resource, stored or not, by its type's code
        :param resource_key: With `resource[type]`: the resource's key value
        :param attributes: Asserted attributes, as `attributes[<type>.<attribute>]=<value>`; a stored resource's own win
        :param if_none_match: The `ETag` of a previous answer"""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/entitlements",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "resource": resource,
                        "resource[type]": resource_type,
                        "resource[key]": resource_key,
                        "attributes": attributes,
                    },
                    structured=("attributes",),
                    deep_object=("attributes",),
                ),
                header_params={
                    "If-None-Match": header_value(if_none_match),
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
        return decode_response(response, EntitlementSnapshot)

    async def check(
        self,
        id_or_external_id: str,
        *,
        feature: str,
        attributes: dict[str, str] | None = None,
        current_count: Decimal | None | Unset = UNSET,
        explain: bool | None = None,
        requested: Decimal | None | Unset = UNSET,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EntitlementCheck:
        """Check an entitlement

        Whether the customer may use `requested` more of a feature now. The customer and the
        `resource`, if named, must both allow. A limit that bills overage never refuses: `in_overage`
        says the request goes past it. If a refusing limit's usage cannot be read, the check refuses
        with `usage_unavailable` (`reason_type: unavailable`) and a `retry_at` 30 seconds ahead.

        :param attributes: Attributes of the resource, `{"site.environment": "staging"}`, for rows with a `condition`; a stored resource's own values win.
        :param current_count: A limit counted by your app: the count to check, instead of the last one reported.
        :param explain: Adds how each level's value was made (`explain` on each level).
        :param feature: The feature, by code or id.
        :param requested: The units about to be used; 1 by default. `0` asks whether the customer is still within the limit: refused once usage is already past a limit that refuses, as a credit balance below 0 is.
        :param resource: The resource the use is for, stored or not: `{"id": "res_…"}`, or `{"type": "site", "key": "s1"}`. Left out: the customer as a whole."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/entitlements/check",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    CheckEntitlement(
                        attributes=attributes,
                        current_count=current_count,
                        explain=explain,
                        feature=feature,
                        requested=requested,
                        resource=resource,
                    ),
                    CheckEntitlement,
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
        return decode_response(response, EntitlementCheck)

    async def retrieve_for_customer(
        self,
        id_or_external_id: str,
        feature: str,
        *,
        resource: str | None = None,
        resource_type: str | None = None,
        resource_key: str | None = None,
        attributes: dict[str, str] | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomerEntitlementRead:
        """Get what a customer may use of a feature

        One feature of the snapshot (code or id), with the same query and the same warnings; it
        carries no `ETag`.

        :param resource: A stored resource of the customer, by id
        :param resource_type: With `resource[key]`: a resource, stored or not, by its type's code
        :param resource_key: With `resource[type]`: the resource's key value
        :param attributes: Asserted attributes, as `attributes[<type>.<attribute>]=<value>`"""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/entitlements/{feature}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "feature": feature,
                },
                query_params=serialize_query_params(
                    {
                        "resource": resource,
                        "resource[type]": resource_type,
                        "resource[key]": resource_key,
                        "attributes": attributes,
                    },
                    structured=("attributes",),
                    deep_object=("attributes",),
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
        return decode_response(response, CustomerEntitlementRead)

    async def check_by_query(
        self,
        id_or_external_id: str,
        feature: str,
        *,
        requested: str | None = None,
        current_count: str | None = None,
        explain: bool | None = None,
        resource: str | None = None,
        resource_type: str | None = None,
        resource_key: str | None = None,
        attributes: dict[str, str] | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EntitlementCheck:
        """Check an entitlement (GET)

        The `GET` form of `POST …/entitlements/check`, its inputs as query parameters: `resource`
        (an id) or `resource[type]` and `resource[key]`, and `attributes[<type>.<attribute>]=<value>`.

        :param requested: The units about to be used, a decimal string; 1 by default. `0` asks whether the customer is still within the limit: refused once usage is already past a limit that refuses, as a credit balance below 0 is.
        :param current_count: A limit counted by your app: the count to check, instead of the last one reported.
        :param explain: Adds how each level's value was made (`explain` on each level).
        :param resource: A stored resource of the customer, by id
        :param resource_type: With `resource[key]`: a resource, stored or not, by its type's code
        :param resource_key: With `resource[type]`: the resource's key value
        :param attributes: Asserted attributes, as `attributes[<type>.<attribute>]=<value>`"""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/entitlements/{feature}/check",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "feature": feature,
                },
                query_params=serialize_query_params(
                    {
                        "requested": requested,
                        "current_count": current_count,
                        "explain": explain,
                        "resource": resource,
                        "resource[type]": resource_type,
                        "resource[key]": resource_key,
                        "attributes": attributes,
                    },
                    structured=("attributes",),
                    deep_object=("attributes",),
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
        return decode_response(response, EntitlementCheck)

    async def report_usage(
        self,
        id_or_external_id: str,
        feature: str,
        *,
        idempotency_key: str,
        add: Decimal | None | Unset = UNSET,
        at: datetime | None | Unset = UNSET,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        set: Decimal | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AppCount:
        """Report usage counted by your app

        For a limit your app counts: `set` the count, or `add` to it, for the customer or one
        resource. An `Idempotency-Key` is required and kept with the count for the tenant's retention
        (7 days by default): a retry answers its first count, applying nothing. A report older than
        the last `set` is recorded and changes nothing.

        :param add: A change of the count.
        :param at: When the count was true; the time received by default.
        :param resource: The resource counted, stored or not: `{"id": …}`, or `{"type": …, "key": …}`. Left out: the customer as a whole.
        :param set: The count now, not negative.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/entitlements/{feature}/usage",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "feature": feature,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ReportUsage(
                        add=add,
                        at=at,
                        resource=resource,
                        set=set,
                    ),
                    ReportUsage,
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
        return decode_response(response, AppCount)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Entitlement:
        """Get an entitlement

        The open version of a row, whatever owns it: a feature's defaults, a plan version, an add-on,
        a subscription or a customer. A revoked row is not found; its history still reads."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/entitlements/{id}",
                path_params={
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

    def list_history(
        self,
        id: str,
        *,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Entitlement, AsyncEntitlementsListHistoryPage]:
        """List an entitlement's history

        Every version of the row, newest first: each edit revoked the version before it, and a
        revoked row's last version carries `revoked_at` and `revoked_by`.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        async def fetch(page_param: str | None) -> EntitlementHistory:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/entitlements/{id}/history",
                    path_params={
                        "id": id,
                    },
                    query_params=serialize_query_params(
                        {
                            "limit": limit,
                            "after": page_param,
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
            return decode_response(response, EntitlementHistory)

        paging = CursorPaging[EntitlementHistory, Entitlement](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncEntitlementsListHistoryPage._first(fetch, after, paging)
        )

    async def list_for_subscription(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SubscriptionEntitlementList:
        """List what a subscription grants

        Each feature the subscription includes, with the value deciding at its level (another
        subscription's when it decides, this one's own then in `own_grant`), its policy and its usage,
        then the features no subscription includes (defaults and overrides). Not paged: a tenant's
        features are its catalog."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/entitlements",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, SubscriptionEntitlementList)

    async def retrieve_for_subscription(
        self,
        id_or_external_id: str,
        feature: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SubscriptionEntitlementList:
        """Get what a subscription grants of a feature

        The feature (code or id) as the subscription's list reads it: one entry per level it is
        included at, sorted by resource. A feature the list does not hold is not found."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/entitlements/{feature}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "feature": feature,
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
        return decode_response(response, SubscriptionEntitlementList)


class AsyncEntitlementsWithRawResponse:
    """The methods of :class:`AsyncEntitlements`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncEntitlements) -> None:
        self._resource = resource
        self.list_for_customer = async_to_raw_response_wrapper(
            resource.list_for_customer
        )
        self.check = async_to_raw_response_wrapper(resource.check)
        self.retrieve_for_customer = async_to_raw_response_wrapper(
            resource.retrieve_for_customer
        )
        self.check_by_query = async_to_raw_response_wrapper(resource.check_by_query)
        self.report_usage = async_to_raw_response_wrapper(resource.report_usage)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.list_history = async_to_raw_response_wrapper(resource.list_history)
        self.list_for_subscription = async_to_raw_response_wrapper(
            resource.list_for_subscription
        )
        self.retrieve_for_subscription = async_to_raw_response_wrapper(
            resource.retrieve_for_subscription
        )

    @property
    def overrides(self) -> AsyncEntitlementsOverridesWithRawResponse:
        """The overrides API."""
        return AsyncEntitlementsOverridesWithRawResponse(self._resource.overrides)


class Entitlements(ApiBaseSync):
    """Entitlements API."""

    @property
    def with_raw_response(self) -> EntitlementsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return EntitlementsWithRawResponse(self)

    @functools.cached_property
    def overrides(self) -> EntitlementsOverrides:
        """The overrides API."""
        return EntitlementsOverrides(self._cfg, self._httpx_client)

    def list_for_customer(
        self,
        id_or_external_id: str,
        *,
        resource: str | None = None,
        resource_type: str | None = None,
        resource_key: str | None = None,
        attributes: dict[str, str] | None = None,
        if_none_match: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EntitlementSnapshot:
        """List what a customer may use

        Every feature, for the customer and for the resource named by `resource` (a stored
        resource's id) or `resource[type]` and `resource[key]`. The `ETag` changes with values, not
        usage: send it as `If-None-Match` for a `304`. Usage that cannot be read leaves out `used`,
        with the warning `usage_unavailable`.

        :param resource: A stored resource of the customer, by id
        :param resource_type: With `resource[key]`: a resource, stored or not, by its type's code
        :param resource_key: With `resource[type]`: the resource's key value
        :param attributes: Asserted attributes, as `attributes[<type>.<attribute>]=<value>`; a stored resource's own win
        :param if_none_match: The `ETag` of a previous answer"""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/entitlements",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "resource": resource,
                        "resource[type]": resource_type,
                        "resource[key]": resource_key,
                        "attributes": attributes,
                    },
                    structured=("attributes",),
                    deep_object=("attributes",),
                ),
                header_params={
                    "If-None-Match": header_value(if_none_match),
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
        return decode_response(response, EntitlementSnapshot)

    def check(
        self,
        id_or_external_id: str,
        *,
        feature: str,
        attributes: dict[str, str] | None = None,
        current_count: Decimal | None | Unset = UNSET,
        explain: bool | None = None,
        requested: Decimal | None | Unset = UNSET,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EntitlementCheck:
        """Check an entitlement

        Whether the customer may use `requested` more of a feature now. The customer and the
        `resource`, if named, must both allow. A limit that bills overage never refuses: `in_overage`
        says the request goes past it. If a refusing limit's usage cannot be read, the check refuses
        with `usage_unavailable` (`reason_type: unavailable`) and a `retry_at` 30 seconds ahead.

        :param attributes: Attributes of the resource, `{"site.environment": "staging"}`, for rows with a `condition`; a stored resource's own values win.
        :param current_count: A limit counted by your app: the count to check, instead of the last one reported.
        :param explain: Adds how each level's value was made (`explain` on each level).
        :param feature: The feature, by code or id.
        :param requested: The units about to be used; 1 by default. `0` asks whether the customer is still within the limit: refused once usage is already past a limit that refuses, as a credit balance below 0 is.
        :param resource: The resource the use is for, stored or not: `{"id": "res_…"}`, or `{"type": "site", "key": "s1"}`. Left out: the customer as a whole."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/entitlements/check",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    CheckEntitlement(
                        attributes=attributes,
                        current_count=current_count,
                        explain=explain,
                        feature=feature,
                        requested=requested,
                        resource=resource,
                    ),
                    CheckEntitlement,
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
        return decode_response(response, EntitlementCheck)

    def retrieve_for_customer(
        self,
        id_or_external_id: str,
        feature: str,
        *,
        resource: str | None = None,
        resource_type: str | None = None,
        resource_key: str | None = None,
        attributes: dict[str, str] | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomerEntitlementRead:
        """Get what a customer may use of a feature

        One feature of the snapshot (code or id), with the same query and the same warnings; it
        carries no `ETag`.

        :param resource: A stored resource of the customer, by id
        :param resource_type: With `resource[key]`: a resource, stored or not, by its type's code
        :param resource_key: With `resource[type]`: the resource's key value
        :param attributes: Asserted attributes, as `attributes[<type>.<attribute>]=<value>`"""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/entitlements/{feature}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "feature": feature,
                },
                query_params=serialize_query_params(
                    {
                        "resource": resource,
                        "resource[type]": resource_type,
                        "resource[key]": resource_key,
                        "attributes": attributes,
                    },
                    structured=("attributes",),
                    deep_object=("attributes",),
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
        return decode_response(response, CustomerEntitlementRead)

    def check_by_query(
        self,
        id_or_external_id: str,
        feature: str,
        *,
        requested: str | None = None,
        current_count: str | None = None,
        explain: bool | None = None,
        resource: str | None = None,
        resource_type: str | None = None,
        resource_key: str | None = None,
        attributes: dict[str, str] | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EntitlementCheck:
        """Check an entitlement (GET)

        The `GET` form of `POST …/entitlements/check`, its inputs as query parameters: `resource`
        (an id) or `resource[type]` and `resource[key]`, and `attributes[<type>.<attribute>]=<value>`.

        :param requested: The units about to be used, a decimal string; 1 by default. `0` asks whether the customer is still within the limit: refused once usage is already past a limit that refuses, as a credit balance below 0 is.
        :param current_count: A limit counted by your app: the count to check, instead of the last one reported.
        :param explain: Adds how each level's value was made (`explain` on each level).
        :param resource: A stored resource of the customer, by id
        :param resource_type: With `resource[key]`: a resource, stored or not, by its type's code
        :param resource_key: With `resource[type]`: the resource's key value
        :param attributes: Asserted attributes, as `attributes[<type>.<attribute>]=<value>`"""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/entitlements/{feature}/check",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "feature": feature,
                },
                query_params=serialize_query_params(
                    {
                        "requested": requested,
                        "current_count": current_count,
                        "explain": explain,
                        "resource": resource,
                        "resource[type]": resource_type,
                        "resource[key]": resource_key,
                        "attributes": attributes,
                    },
                    structured=("attributes",),
                    deep_object=("attributes",),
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
        return decode_response(response, EntitlementCheck)

    def report_usage(
        self,
        id_or_external_id: str,
        feature: str,
        *,
        idempotency_key: str,
        add: Decimal | None | Unset = UNSET,
        at: datetime | None | Unset = UNSET,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        set: Decimal | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AppCount:
        """Report usage counted by your app

        For a limit your app counts: `set` the count, or `add` to it, for the customer or one
        resource. An `Idempotency-Key` is required and kept with the count for the tenant's retention
        (7 days by default): a retry answers its first count, applying nothing. A report older than
        the last `set` is recorded and changes nothing.

        :param add: A change of the count.
        :param at: When the count was true; the time received by default.
        :param resource: The resource counted, stored or not: `{"id": …}`, or `{"type": …, "key": …}`. Left out: the customer as a whole.
        :param set: The count now, not negative.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/entitlements/{feature}/usage",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "feature": feature,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ReportUsage(
                        add=add,
                        at=at,
                        resource=resource,
                        set=set,
                    ),
                    ReportUsage,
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
        return decode_response(response, AppCount)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Entitlement:
        """Get an entitlement

        The open version of a row, whatever owns it: a feature's defaults, a plan version, an add-on,
        a subscription or a customer. A revoked row is not found; its history still reads."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/entitlements/{id}",
                path_params={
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

    def list_history(
        self,
        id: str,
        *,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EntitlementsListHistoryPage:
        """List an entitlement's history

        Every version of the row, newest first: each edit revoked the version before it, and a
        revoked row's last version carries `revoked_at` and `revoked_by`.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        def fetch(page_param: str | None) -> EntitlementHistory:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/entitlements/{id}/history",
                    path_params={
                        "id": id,
                    },
                    query_params=serialize_query_params(
                        {
                            "limit": limit,
                            "after": page_param,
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
            return decode_response(response, EntitlementHistory)

        paging = CursorPaging[EntitlementHistory, Entitlement](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return EntitlementsListHistoryPage._first(fetch, after, paging)

    def list_for_subscription(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SubscriptionEntitlementList:
        """List what a subscription grants

        Each feature the subscription includes, with the value deciding at its level (another
        subscription's when it decides, this one's own then in `own_grant`), its policy and its usage,
        then the features no subscription includes (defaults and overrides). Not paged: a tenant's
        features are its catalog."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/entitlements",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, SubscriptionEntitlementList)

    def retrieve_for_subscription(
        self,
        id_or_external_id: str,
        feature: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SubscriptionEntitlementList:
        """Get what a subscription grants of a feature

        The feature (code or id) as the subscription's list reads it: one entry per level it is
        included at, sorted by resource. A feature the list does not hold is not found."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/entitlements/{feature}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "feature": feature,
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
        return decode_response(response, SubscriptionEntitlementList)


class EntitlementsWithRawResponse:
    """The methods of :class:`Entitlements`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Entitlements) -> None:
        self._resource = resource
        self.list_for_customer = to_raw_response_wrapper(resource.list_for_customer)
        self.check = to_raw_response_wrapper(resource.check)
        self.retrieve_for_customer = to_raw_response_wrapper(
            resource.retrieve_for_customer
        )
        self.check_by_query = to_raw_response_wrapper(resource.check_by_query)
        self.report_usage = to_raw_response_wrapper(resource.report_usage)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.list_history = to_raw_response_wrapper(resource.list_history)
        self.list_for_subscription = to_raw_response_wrapper(
            resource.list_for_subscription
        )
        self.retrieve_for_subscription = to_raw_response_wrapper(
            resource.retrieve_for_subscription
        )

    @property
    def overrides(self) -> EntitlementsOverridesWithRawResponse:
        """The overrides API."""
        return EntitlementsOverridesWithRawResponse(self._resource.overrides)
