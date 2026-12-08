# this file is @generated
"""Rollouts API."""

from __future__ import annotations

import builtins
import typing as t
from decimal import Decimal

from .. import models as _models
from ..models import (
    CancelRollout,
    CreateRollout,
    Order,
    OrderLiteral,
    PriceChangeList,
    Rollout,
    RolloutCustomersInput,
    RolloutKind,
    RolloutKindLiteral,
    RolloutList,
    RolloutSegment,
    RolloutSegmentLiteral,
    RolloutSettingsInput,
    RolloutStatus,
    RolloutSubscription,
    RolloutSubscriptionList,
    RolloutSubscriptionStatus,
    ScheduleRollout,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncRolloutsListPage,
    AsyncRolloutsListSubscriptionsPage,
    RolloutsListPage,
    RolloutsListSubscriptionsPage,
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
        RolloutCustomersInputParam,
        RolloutSettingsInputParam,
    )


class AsyncRollouts(ApiBaseAsync):
    """Rollouts API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncRolloutsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncRolloutsWithRawResponse(self)

    def list(
        self,
        *,
        status: builtins.list[RolloutStatus] | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Rollout, AsyncRolloutsListPage]:
        """List rollouts

        Plan feature.

        The tenant's rollouts, newest first unless `order=asc`, paged by cursor.

        :param status: Only those in one of these statuses: repeat the parameter for several.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> RolloutList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/rollouts",
                    query_params=serialize_query_params(
                        {
                            "status": status,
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
            return decode_response(response, RolloutList)

        paging = CursorPaging[RolloutList, Rollout](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncRolloutsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        kind: RolloutKind | RolloutKindLiteral | str,
        name: str,
        source_plan: str,
        currencies: builtins.list[str] | None = None,
        customers: RolloutCustomersInput
        | RolloutCustomersInputParam
        | None
        | Unset = UNSET,
        index_percent: Decimal | None | Unset = UNSET,
        retire_source: bool | None = None,
        settings: RolloutSettingsInput
        | RolloutSettingsInputParam
        | None
        | Unset = UNSET,
        source_versions: builtins.list[int] | None = None,
        target_plan: str | None | Unset = UNSET,
        target_version: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Rollout:
        """Create a rollout

        Plan feature.

        A draft, its dry run: each live subscription of the cohort is prepared in the background, its
        proposal read in `GET /rollouts/{id}/subscriptions`. Nothing is written on a subscription
        until the rollout is scheduled.

        :param currencies: Only the subscriptions in these currencies; empty: every currency.
        :param index_percent: An indexation's percent: more than -100, at most 100, not 0.
        :param name: 1 to 200 characters.
        :param retire_source: A plan move archiving its source plan when scheduled; false by default.
        :param source_plan: The plan whose live subscriptions move, by id or code.
        :param source_versions: Its versions whose subscriptions move; empty: every version but the target.
        :param target_plan: A move's plan, by id or code: the source plan when left out (a version move).
        :param target_version: A move's published version of `target_plan`; its latest when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/rollouts",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateRollout(
                        currencies=currencies,
                        customers=customers,
                        index_percent=index_percent,
                        kind=kind,
                        name=name,
                        retire_source=retire_source,
                        settings=settings,
                        source_plan=source_plan,
                        source_versions=source_versions,
                        target_plan=target_plan,
                        target_version=target_version,
                    ),
                    CreateRollout,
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
        return decode_response(response, Rollout)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Rollout:
        """Get a rollout

        Plan feature."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/rollouts/{id}",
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
        return decode_response(response, Rollout)

    async def cancel(
        self,
        id: str,
        *,
        reason: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Rollout:
        """Cancel a rollout

        Plan feature.

        A draft is dropped. A scheduled rollout withdraws every change not live yet, its subscriptions
        staying on their current prices; a customer already told is told it will not happen. Changes
        already live stay. A source plan the rollout archived is unarchived.

        :param reason: Why, kept in its activity.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/rollouts/{id}/cancel",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CancelRollout(
                        reason=reason,
                    ),
                    CancelRollout,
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
        return decode_response(response, Rollout)

    async def schedule(
        self,
        id: str,
        *,
        revision: int,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Rollout:
        """Schedule a rollout

        Plan feature.

        A draft whose subscriptions are all prepared is scheduled: each change is written on its
        subscription and each customer told on their notice date. A plan move retiring its source
        archives that plan. Sales-led subscriptions under owner review wait for their owner.

        :param revision: The `revision` of the draft read: refused when its settings changed since.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/rollouts/{id}/schedule",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ScheduleRollout(
                        revision=revision,
                    ),
                    ScheduleRollout,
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
        return decode_response(response, Rollout)

    def list_subscriptions(
        self,
        id: str,
        *,
        status: builtins.list[RolloutSubscriptionStatus] | None = None,
        segment: RolloutSegment | RolloutSegmentLiteral | str | None = None,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[RolloutSubscription, AsyncRolloutsListSubscriptionsPage]:
        """List a rollout's subscriptions

        Plan feature.

        Every live subscription of its cohort, kept or left out with why, by subscription id, paged
        by cursor: what each is proposed, or was written.

        :param status: Only those in one of these statuses: repeat the parameter for several.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        async def fetch(page_param: str | None) -> RolloutSubscriptionList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/rollouts/{id}/subscriptions",
                    path_params={
                        "id": id,
                    },
                    query_params=serialize_query_params(
                        {
                            "status": status,
                            "segment": segment,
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
            return decode_response(response, RolloutSubscriptionList)

        paging = CursorPaging[RolloutSubscriptionList, RolloutSubscription](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncRolloutsListSubscriptionsPage._first(fetch, after, paging)
        )

    async def list_subscription_price_changes(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PriceChangeList:
        """List a subscription's price changes

        Plan feature.

        The changes rollouts wrote on the subscription and still ahead of it, by date, as its customer
        is told them."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/price-changes",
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
        return decode_response(response, PriceChangeList)


class AsyncRolloutsWithRawResponse:
    """The methods of :class:`AsyncRollouts`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncRollouts) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.cancel = async_to_raw_response_wrapper(resource.cancel)
        self.schedule = async_to_raw_response_wrapper(resource.schedule)
        self.list_subscriptions = async_to_raw_response_wrapper(
            resource.list_subscriptions
        )
        self.list_subscription_price_changes = async_to_raw_response_wrapper(
            resource.list_subscription_price_changes
        )


class Rollouts(ApiBaseSync):
    """Rollouts API."""

    @property
    def with_raw_response(self) -> RolloutsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return RolloutsWithRawResponse(self)

    def list(
        self,
        *,
        status: builtins.list[RolloutStatus] | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RolloutsListPage:
        """List rollouts

        Plan feature.

        The tenant's rollouts, newest first unless `order=asc`, paged by cursor.

        :param status: Only those in one of these statuses: repeat the parameter for several.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> RolloutList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/rollouts",
                    query_params=serialize_query_params(
                        {
                            "status": status,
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
            return decode_response(response, RolloutList)

        paging = CursorPaging[RolloutList, Rollout](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return RolloutsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        kind: RolloutKind | RolloutKindLiteral | str,
        name: str,
        source_plan: str,
        currencies: builtins.list[str] | None = None,
        customers: RolloutCustomersInput
        | RolloutCustomersInputParam
        | None
        | Unset = UNSET,
        index_percent: Decimal | None | Unset = UNSET,
        retire_source: bool | None = None,
        settings: RolloutSettingsInput
        | RolloutSettingsInputParam
        | None
        | Unset = UNSET,
        source_versions: builtins.list[int] | None = None,
        target_plan: str | None | Unset = UNSET,
        target_version: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Rollout:
        """Create a rollout

        Plan feature.

        A draft, its dry run: each live subscription of the cohort is prepared in the background, its
        proposal read in `GET /rollouts/{id}/subscriptions`. Nothing is written on a subscription
        until the rollout is scheduled.

        :param currencies: Only the subscriptions in these currencies; empty: every currency.
        :param index_percent: An indexation's percent: more than -100, at most 100, not 0.
        :param name: 1 to 200 characters.
        :param retire_source: A plan move archiving its source plan when scheduled; false by default.
        :param source_plan: The plan whose live subscriptions move, by id or code.
        :param source_versions: Its versions whose subscriptions move; empty: every version but the target.
        :param target_plan: A move's plan, by id or code: the source plan when left out (a version move).
        :param target_version: A move's published version of `target_plan`; its latest when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/rollouts",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateRollout(
                        currencies=currencies,
                        customers=customers,
                        index_percent=index_percent,
                        kind=kind,
                        name=name,
                        retire_source=retire_source,
                        settings=settings,
                        source_plan=source_plan,
                        source_versions=source_versions,
                        target_plan=target_plan,
                        target_version=target_version,
                    ),
                    CreateRollout,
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
        return decode_response(response, Rollout)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Rollout:
        """Get a rollout

        Plan feature."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/rollouts/{id}",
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
        return decode_response(response, Rollout)

    def cancel(
        self,
        id: str,
        *,
        reason: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Rollout:
        """Cancel a rollout

        Plan feature.

        A draft is dropped. A scheduled rollout withdraws every change not live yet, its subscriptions
        staying on their current prices; a customer already told is told it will not happen. Changes
        already live stay. A source plan the rollout archived is unarchived.

        :param reason: Why, kept in its activity.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/rollouts/{id}/cancel",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CancelRollout(
                        reason=reason,
                    ),
                    CancelRollout,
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
        return decode_response(response, Rollout)

    def schedule(
        self,
        id: str,
        *,
        revision: int,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Rollout:
        """Schedule a rollout

        Plan feature.

        A draft whose subscriptions are all prepared is scheduled: each change is written on its
        subscription and each customer told on their notice date. A plan move retiring its source
        archives that plan. Sales-led subscriptions under owner review wait for their owner.

        :param revision: The `revision` of the draft read: refused when its settings changed since.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/rollouts/{id}/schedule",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ScheduleRollout(
                        revision=revision,
                    ),
                    ScheduleRollout,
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
        return decode_response(response, Rollout)

    def list_subscriptions(
        self,
        id: str,
        *,
        status: builtins.list[RolloutSubscriptionStatus] | None = None,
        segment: RolloutSegment | RolloutSegmentLiteral | str | None = None,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RolloutsListSubscriptionsPage:
        """List a rollout's subscriptions

        Plan feature.

        Every live subscription of its cohort, kept or left out with why, by subscription id, paged
        by cursor: what each is proposed, or was written.

        :param status: Only those in one of these statuses: repeat the parameter for several.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        def fetch(page_param: str | None) -> RolloutSubscriptionList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/rollouts/{id}/subscriptions",
                    path_params={
                        "id": id,
                    },
                    query_params=serialize_query_params(
                        {
                            "status": status,
                            "segment": segment,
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
            return decode_response(response, RolloutSubscriptionList)

        paging = CursorPaging[RolloutSubscriptionList, RolloutSubscription](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return RolloutsListSubscriptionsPage._first(fetch, after, paging)

    def list_subscription_price_changes(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PriceChangeList:
        """List a subscription's price changes

        Plan feature.

        The changes rollouts wrote on the subscription and still ahead of it, by date, as its customer
        is told them."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/price-changes",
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
        return decode_response(response, PriceChangeList)


class RolloutsWithRawResponse:
    """The methods of :class:`Rollouts`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Rollouts) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.cancel = to_raw_response_wrapper(resource.cancel)
        self.schedule = to_raw_response_wrapper(resource.schedule)
        self.list_subscriptions = to_raw_response_wrapper(resource.list_subscriptions)
        self.list_subscription_price_changes = to_raw_response_wrapper(
            resource.list_subscription_price_changes
        )
