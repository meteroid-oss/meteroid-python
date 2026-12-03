# this file is @generated
"""Checks API."""

from __future__ import annotations

import typing as t
from decimal import Decimal

from .. import models as _models
from ..models import (
    EntitlementCheck,
)
from ..serialization import UNSET, Unset
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
    serialize_query_params,
)


class AsyncChecks(ApiBaseAsync):
    """Checks API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncChecksWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncChecksWithRawResponse(self)

    async def check_entitlement(
        self,
        id_or_alias: str,
        feature_id_or_code: str,
        *,
        requested: Decimal | None = None,
        current_count: Decimal | None = None,
        explain: bool | None = None,
        subscription_id: str | None = None,
        resources: dict[str, str] | None = None,
        attributes: dict[str, str] | None = None,
        group: dict[str, str] | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EntitlementCheck:
        """Check customer entitlement

        Beta: this operation may change in a minor release.

        Plan feature.

        Whether the customer may consume `requested` more of a feature right now, at every level of
        the path: the customer, and the resource named by `resources[<key>]=<value>`, with asserted
        attributes as `attributes[<type>.<attribute>]=<value>`. Each level answers from its own value
        and usage, and all must allow. A limit that allows overage never refuses: `in_overage` tells
        when the request goes beyond it. Usage that cannot be read refuses a limit that denies with
        `USAGE_UNAVAILABLE` (`reason_type: unavailable`), and warns `usage_unavailable`. `explain` and
        `current_count` take a server key.

        Beta: the request and response shapes of this endpoint may change before general availability.

        :param requested: Units about to be consumed. Defaults to 1. `0` asks whether the customer is still within the limit: refused once usage is already past a limit that refuses, as a credit balance below 0 is.
        :param current_count: Limits counted by your app: replaces the stored count for this request. Server key only.
        :param explain: Adds how each level's value was built. Server key only.
        :param subscription_id: Deprecated: also applies that subscription's credit at zero, as before. The subscription deciding the feature still answers for its value.
        :param resources: At most one resource, as `resources[<key>]=<value>`
        :param attributes: Asserted attributes, as `attributes[<type>.<attribute>]=<value>`
        :param group: No longer supported: limits are not grouped, and a check sending `group[<property>]` is refused with 400"""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v1/customers/{id_or_alias}/entitlements/{feature_id_or_code}/check",
                path_params={
                    "id_or_alias": id_or_alias,
                    "feature_id_or_code": feature_id_or_code,
                },
                query_params=serialize_query_params(
                    {
                        "requested": requested,
                        "current_count": current_count,
                        "explain": explain,
                        "subscription_id": subscription_id,
                        "resources": resources,
                        "attributes": attributes,
                        "group": group,
                    },
                    structured=(
                        "resources",
                        "attributes",
                        "group",
                    ),
                    deep_object=(
                        "resources",
                        "attributes",
                        "group",
                    ),
                ),
                error_types={
                    "default": _models.RestErrorResponse,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, EntitlementCheck)


class AsyncChecksWithRawResponse:
    """The methods of :class:`AsyncChecks`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncChecks) -> None:
        self.check_entitlement = async_to_raw_response_wrapper(
            resource.check_entitlement
        )


class Checks(ApiBaseSync):
    """Checks API."""

    @property
    def with_raw_response(self) -> ChecksWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return ChecksWithRawResponse(self)

    def check_entitlement(
        self,
        id_or_alias: str,
        feature_id_or_code: str,
        *,
        requested: Decimal | None = None,
        current_count: Decimal | None = None,
        explain: bool | None = None,
        subscription_id: str | None = None,
        resources: dict[str, str] | None = None,
        attributes: dict[str, str] | None = None,
        group: dict[str, str] | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EntitlementCheck:
        """Check customer entitlement

        Beta: this operation may change in a minor release.

        Plan feature.

        Whether the customer may consume `requested` more of a feature right now, at every level of
        the path: the customer, and the resource named by `resources[<key>]=<value>`, with asserted
        attributes as `attributes[<type>.<attribute>]=<value>`. Each level answers from its own value
        and usage, and all must allow. A limit that allows overage never refuses: `in_overage` tells
        when the request goes beyond it. Usage that cannot be read refuses a limit that denies with
        `USAGE_UNAVAILABLE` (`reason_type: unavailable`), and warns `usage_unavailable`. `explain` and
        `current_count` take a server key.

        Beta: the request and response shapes of this endpoint may change before general availability.

        :param requested: Units about to be consumed. Defaults to 1. `0` asks whether the customer is still within the limit: refused once usage is already past a limit that refuses, as a credit balance below 0 is.
        :param current_count: Limits counted by your app: replaces the stored count for this request. Server key only.
        :param explain: Adds how each level's value was built. Server key only.
        :param subscription_id: Deprecated: also applies that subscription's credit at zero, as before. The subscription deciding the feature still answers for its value.
        :param resources: At most one resource, as `resources[<key>]=<value>`
        :param attributes: Asserted attributes, as `attributes[<type>.<attribute>]=<value>`
        :param group: No longer supported: limits are not grouped, and a check sending `group[<property>]` is refused with 400"""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v1/customers/{id_or_alias}/entitlements/{feature_id_or_code}/check",
                path_params={
                    "id_or_alias": id_or_alias,
                    "feature_id_or_code": feature_id_or_code,
                },
                query_params=serialize_query_params(
                    {
                        "requested": requested,
                        "current_count": current_count,
                        "explain": explain,
                        "subscription_id": subscription_id,
                        "resources": resources,
                        "attributes": attributes,
                        "group": group,
                    },
                    structured=(
                        "resources",
                        "attributes",
                        "group",
                    ),
                    deep_object=(
                        "resources",
                        "attributes",
                        "group",
                    ),
                ),
                error_types={
                    "default": _models.RestErrorResponse,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        return decode_response(response, EntitlementCheck)


class ChecksWithRawResponse:
    """The methods of :class:`Checks`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Checks) -> None:
        self.check_entitlement = to_raw_response_wrapper(resource.check_entitlement)
