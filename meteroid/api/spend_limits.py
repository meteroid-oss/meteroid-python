# this file is @generated
"""Spend limits API."""

from __future__ import annotations

import builtins
import typing as t

from .. import models as _models
from ..models import (
    CreateSpendLimit,
    Order,
    OrderLiteral,
    SpendLimit,
    SpendLimitAction,
    SpendLimitActionLiteral,
    SpendLimitList,
    SpendLimitSetBy,
    SpendLimitSetByLiteral,
    UpdateSpendLimit,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncSpendLimitsListPage,
    SpendLimitsListPage,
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


class AsyncSpendLimits(ApiBaseAsync):
    """Spend limits API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncSpendLimitsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncSpendLimitsWithRawResponse(self)

    def list(
        self,
        id_or_external_id: str,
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
    ) -> AsyncPaginator[SpendLimit, AsyncSpendLimitsListPage]:
        """List a customer's spend limits

        Plan feature.

        Newest first unless `order=asc`, with the usage charges of the customer's current billing
        periods. Archived ones are left out unless asked.

        :param include_archived: Archived limits too; false by default.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> SpendLimitList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/spend-limits",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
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
            return decode_response(response, SpendLimitList)

        paging = CursorPaging[SpendLimitList, SpendLimit](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncSpendLimitsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        id_or_external_id: str,
        *,
        amount: int,
        currency: str,
        action: SpendLimitAction | SpendLimitActionLiteral | str | None | Unset = UNSET,
        notify_customer: bool | None | Unset = UNSET,
        set_by: SpendLimitSetBy | SpendLimitSetByLiteral | str | None | Unset = UNSET,
        threshold_percents: builtins.list[str] | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SpendLimit:
        """Create a spend limit

        Plan feature.

        Alerts on the customer's usage charges in one currency, at percentages of an amount, by
        webhook and, when `notify_customer`, by email to the customer.

        :param action: `notify` when left out.
        :param amount: In minor units of the currency.
        :param currency: An ISO 4217 currency the customer is billed in. A customer has one live limit per currency set by you, and one set by the customer.
        :param notify_customer: Whether the customer receives its alerts by email; by default, only for a limit `set_by` the customer.
        :param set_by: `tenant` when left out; `customer` sets it on the customer's behalf, as if from the portal, so they can change it there.
        :param threshold_percents: Whole percents of the amount (1 to 1000, at most 10); 50, 80 and 100 when left out. Reaching the amount always sends an alert.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/spend-limits",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateSpendLimit(
                        action=action,
                        amount=amount,
                        currency=currency,
                        notify_customer=notify_customer,
                        set_by=set_by,
                        threshold_percents=threshold_percents,
                    ),
                    CreateSpendLimit,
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
        return decode_response(response, SpendLimit)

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
    ) -> SpendLimit:
        """Get a spend limit

        Plan feature.

        As the customer's limits list it; an archived one too."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/spend-limits/{id}",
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
        return decode_response(response, SpendLimit)

    async def update(
        self,
        id_or_external_id: str,
        id: str,
        *,
        action: SpendLimitAction | SpendLimitActionLiteral | str | None | Unset = UNSET,
        amount: int | None | Unset = UNSET,
        expected_version: int | None | Unset = UNSET,
        notify_customer: bool | None | Unset = UNSET,
        threshold_percents: builtins.list[str] | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SpendLimit:
        """Update a spend limit

        Plan feature.

        A merge patch of its amount, thresholds, action or `notify_customer`. Send the `version` you
        read as `expected_version`: a limit changed since, for instance by the customer, is refused
        with 409.

        :param amount: In minor units of the limit's currency.
        :param expected_version: Required: the `version` you read. A limit changed since (by the customer, from the portal) is refused with 409.
        :param threshold_percents: Whole percents of the amount (1 to 1000, at most 10), replacing the list."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/customers/{id_or_external_id}/spend-limits/{id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateSpendLimit(
                        action=action,
                        amount=amount,
                        expected_version=expected_version,
                        notify_customer=notify_customer,
                        threshold_percents=threshold_percents,
                    ),
                    UpdateSpendLimit,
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
        return decode_response(response, SpendLimit)

    async def archive(
        self,
        id_or_external_id: str,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SpendLimit:
        """Archive a spend limit

        Plan feature.

        It stops alerting; a reached one sends `spend_limit.cleared`. Archiving an archived limit
        answers it unchanged.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/spend-limits/{id}/archive",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "id": id,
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
        return decode_response(response, SpendLimit)

    async def unarchive(
        self,
        id_or_external_id: str,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SpendLimit:
        """Unarchive a spend limit

        Plan feature.

        It alerts again, from its current spend. Unarchiving a live limit answers it unchanged; a
        live limit in the same currency set by the same party refuses it (`409`).

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/spend-limits/{id}/unarchive",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "id": id,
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
        return decode_response(response, SpendLimit)


class AsyncSpendLimitsWithRawResponse:
    """The methods of :class:`AsyncSpendLimits`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncSpendLimits) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class SpendLimits(ApiBaseSync):
    """Spend limits API."""

    @property
    def with_raw_response(self) -> SpendLimitsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return SpendLimitsWithRawResponse(self)

    def list(
        self,
        id_or_external_id: str,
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
    ) -> SpendLimitsListPage:
        """List a customer's spend limits

        Plan feature.

        Newest first unless `order=asc`, with the usage charges of the customer's current billing
        periods. Archived ones are left out unless asked.

        :param include_archived: Archived limits too; false by default.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> SpendLimitList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers/{id_or_external_id}/spend-limits",
                    path_params={
                        "id_or_external_id": id_or_external_id,
                    },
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
            return decode_response(response, SpendLimitList)

        paging = CursorPaging[SpendLimitList, SpendLimit](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return SpendLimitsListPage._first(fetch, after, paging)

    def create(
        self,
        id_or_external_id: str,
        *,
        amount: int,
        currency: str,
        action: SpendLimitAction | SpendLimitActionLiteral | str | None | Unset = UNSET,
        notify_customer: bool | None | Unset = UNSET,
        set_by: SpendLimitSetBy | SpendLimitSetByLiteral | str | None | Unset = UNSET,
        threshold_percents: builtins.list[str] | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SpendLimit:
        """Create a spend limit

        Plan feature.

        Alerts on the customer's usage charges in one currency, at percentages of an amount, by
        webhook and, when `notify_customer`, by email to the customer.

        :param action: `notify` when left out.
        :param amount: In minor units of the currency.
        :param currency: An ISO 4217 currency the customer is billed in. A customer has one live limit per currency set by you, and one set by the customer.
        :param notify_customer: Whether the customer receives its alerts by email; by default, only for a limit `set_by` the customer.
        :param set_by: `tenant` when left out; `customer` sets it on the customer's behalf, as if from the portal, so they can change it there.
        :param threshold_percents: Whole percents of the amount (1 to 1000, at most 10); 50, 80 and 100 when left out. Reaching the amount always sends an alert.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/spend-limits",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateSpendLimit(
                        action=action,
                        amount=amount,
                        currency=currency,
                        notify_customer=notify_customer,
                        set_by=set_by,
                        threshold_percents=threshold_percents,
                    ),
                    CreateSpendLimit,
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
        return decode_response(response, SpendLimit)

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
    ) -> SpendLimit:
        """Get a spend limit

        Plan feature.

        As the customer's limits list it; an archived one too."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/spend-limits/{id}",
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
        return decode_response(response, SpendLimit)

    def update(
        self,
        id_or_external_id: str,
        id: str,
        *,
        action: SpendLimitAction | SpendLimitActionLiteral | str | None | Unset = UNSET,
        amount: int | None | Unset = UNSET,
        expected_version: int | None | Unset = UNSET,
        notify_customer: bool | None | Unset = UNSET,
        threshold_percents: builtins.list[str] | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SpendLimit:
        """Update a spend limit

        Plan feature.

        A merge patch of its amount, thresholds, action or `notify_customer`. Send the `version` you
        read as `expected_version`: a limit changed since, for instance by the customer, is refused
        with 409.

        :param amount: In minor units of the limit's currency.
        :param expected_version: Required: the `version` you read. A limit changed since (by the customer, from the portal) is refused with 409.
        :param threshold_percents: Whole percents of the amount (1 to 1000, at most 10), replacing the list."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/customers/{id_or_external_id}/spend-limits/{id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateSpendLimit(
                        action=action,
                        amount=amount,
                        expected_version=expected_version,
                        notify_customer=notify_customer,
                        threshold_percents=threshold_percents,
                    ),
                    UpdateSpendLimit,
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
        return decode_response(response, SpendLimit)

    def archive(
        self,
        id_or_external_id: str,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SpendLimit:
        """Archive a spend limit

        Plan feature.

        It stops alerting; a reached one sends `spend_limit.cleared`. Archiving an archived limit
        answers it unchanged.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/spend-limits/{id}/archive",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "id": id,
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
        return decode_response(response, SpendLimit)

    def unarchive(
        self,
        id_or_external_id: str,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SpendLimit:
        """Unarchive a spend limit

        Plan feature.

        It alerts again, from its current spend. Unarchiving a live limit answers it unchanged; a
        live limit in the same currency set by the same party refuses it (`409`).

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/spend-limits/{id}/unarchive",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "id": id,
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
        return decode_response(response, SpendLimit)


class SpendLimitsWithRawResponse:
    """The methods of :class:`SpendLimits`, returning an :class:`APIResponse`."""

    def __init__(self, resource: SpendLimits) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
