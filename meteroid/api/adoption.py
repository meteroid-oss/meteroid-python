# this file is @generated
"""Adoption API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    AdoptionAccount,
    AdoptionAccountList,
    CustomerAdoption,
    ReportedMilestone,
    ReportMilestone,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AdoptionListAccountsPage,
    AsyncAdoptionListAccountsPage,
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
        ReportMilestoneParam,
    )


class AsyncAdoption(ApiBaseAsync):
    """Adoption API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncAdoptionWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncAdoptionWithRawResponse(self)

    def list_accounts(
        self,
        *,
        status: str | None = None,
        reason: str | None = None,
        created_within_days: int | None = None,
        motion: str | None = None,
        source: str | None = None,
        campaign: str | None = None,
        plan: str | None = None,
        owner: str | None = None,
        search: str | None = None,
        sort: str | None = None,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[AdoptionAccount, AsyncAdoptionListAccountsPage]:
        """List adoption accounts

        Plan feature.

        Customers on their way to their first payment, the money at stake first: the chase list.
        Recomputed hourly. Needs Analytics.

        :param status: `in_progress`, `stalled` or `completed`, comma separated; every status when left out.
        :param reason: Stall reasons, comma separated.
        :param created_within_days: Customers created in the last N days; all time when left out.
        :param motion: `self_serve`, `sales`, `partner` or `unknown`, comma separated.
        :param source: Sources recorded on the first touch, comma separated.
        :param campaign: Campaigns recorded on the first touch, comma separated.
        :param plan: Plan ids of the current subscription, comma separated.
        :param owner: Owner user ids, comma separated.
        :param search: Matches the name or the external id.
        :param sort: `value` (money at stake first, the default), `days_stuck`, `created` or `name`. `created` and `name` keep their order between the hourly recomputations, for syncing.
        :param limit: 1 to 1000; 100 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        async def fetch(page_param: str | None) -> AdoptionAccountList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/adoption/accounts",
                    query_params=serialize_query_params(
                        {
                            "status": status,
                            "reason": reason,
                            "created_within_days": created_within_days,
                            "motion": motion,
                            "source": source,
                            "campaign": campaign,
                            "plan": plan,
                            "owner": owner,
                            "search": search,
                            "sort": sort,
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
            return decode_response(response, AdoptionAccountList)

        paging = CursorPaging[AdoptionAccountList, AdoptionAccount](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncAdoptionListAccountsPage._first(fetch, after, paging)
        )

    async def retrieve(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomerAdoption:
        """Get a customer's adoption

        Plan feature.

        Its status on the way to its first payment, why it is stalled, and every milestone of your
        adoption definition with when it was reached. Recomputed hourly. Needs Analytics."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/adoption",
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
        return decode_response(response, CustomerAdoption)

    async def report_milestone(
        self,
        id_or_external_id: str,
        body: ReportMilestone | ReportMilestoneParam,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ReportedMilestone:
        """Report a milestone

        Plan feature.

        Records the first time the customer reached one of your `reported` milestones. A repeat
        keeps the first stamp and answers `200` with it; a new stamp answers `201`.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/milestones",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(body, ReportMilestone),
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
        return decode_response(response, ReportedMilestone)

    async def delete_milestone(
        self,
        id_or_external_id: str,
        code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Remove a reported milestone

        Plan feature.

        Deletes a stamp sent by mistake; the customer's state follows on the next hourly pass.
        Usage milestones are derived from events and cannot be removed this way."""
        await self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/customers/{id_or_external_id}/milestones/{code}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "code": code,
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


class AsyncAdoptionWithRawResponse:
    """The methods of :class:`AsyncAdoption`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncAdoption) -> None:
        self.list_accounts = async_to_raw_response_wrapper(resource.list_accounts)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.report_milestone = async_to_raw_response_wrapper(resource.report_milestone)
        self.delete_milestone = async_to_raw_response_wrapper(resource.delete_milestone)


class Adoption(ApiBaseSync):
    """Adoption API."""

    @property
    def with_raw_response(self) -> AdoptionWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AdoptionWithRawResponse(self)

    def list_accounts(
        self,
        *,
        status: str | None = None,
        reason: str | None = None,
        created_within_days: int | None = None,
        motion: str | None = None,
        source: str | None = None,
        campaign: str | None = None,
        plan: str | None = None,
        owner: str | None = None,
        search: str | None = None,
        sort: str | None = None,
        limit: int | None = None,
        after: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AdoptionListAccountsPage:
        """List adoption accounts

        Plan feature.

        Customers on their way to their first payment, the money at stake first: the chase list.
        Recomputed hourly. Needs Analytics.

        :param status: `in_progress`, `stalled` or `completed`, comma separated; every status when left out.
        :param reason: Stall reasons, comma separated.
        :param created_within_days: Customers created in the last N days; all time when left out.
        :param motion: `self_serve`, `sales`, `partner` or `unknown`, comma separated.
        :param source: Sources recorded on the first touch, comma separated.
        :param campaign: Campaigns recorded on the first touch, comma separated.
        :param plan: Plan ids of the current subscription, comma separated.
        :param owner: Owner user ids, comma separated.
        :param search: Matches the name or the external id.
        :param sort: `value` (money at stake first, the default), `days_stuck`, `created` or `name`. `created` and `name` keep their order between the hourly recomputations, for syncing.
        :param limit: 1 to 1000; 100 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`)."""

        def fetch(page_param: str | None) -> AdoptionAccountList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/adoption/accounts",
                    query_params=serialize_query_params(
                        {
                            "status": status,
                            "reason": reason,
                            "created_within_days": created_within_days,
                            "motion": motion,
                            "source": source,
                            "campaign": campaign,
                            "plan": plan,
                            "owner": owner,
                            "search": search,
                            "sort": sort,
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
            return decode_response(response, AdoptionAccountList)

        paging = CursorPaging[AdoptionAccountList, AdoptionAccount](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AdoptionListAccountsPage._first(fetch, after, paging)

    def retrieve(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomerAdoption:
        """Get a customer's adoption

        Plan feature.

        Its status on the way to its first payment, why it is stalled, and every milestone of your
        adoption definition with when it was reached. Recomputed hourly. Needs Analytics."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/adoption",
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
        return decode_response(response, CustomerAdoption)

    def report_milestone(
        self,
        id_or_external_id: str,
        body: ReportMilestone | ReportMilestoneParam,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ReportedMilestone:
        """Report a milestone

        Plan feature.

        Records the first time the customer reached one of your `reported` milestones. A repeat
        keeps the first stamp and answers `200` with it; a new stamp answers `201`.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/milestones",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(body, ReportMilestone),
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
        return decode_response(response, ReportedMilestone)

    def delete_milestone(
        self,
        id_or_external_id: str,
        code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Remove a reported milestone

        Plan feature.

        Deletes a stamp sent by mistake; the customer's state follows on the next hourly pass.
        Usage milestones are derived from events and cannot be removed this way."""
        self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/customers/{id_or_external_id}/milestones/{code}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "code": code,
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


class AdoptionWithRawResponse:
    """The methods of :class:`Adoption`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Adoption) -> None:
        self.list_accounts = to_raw_response_wrapper(resource.list_accounts)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.report_milestone = to_raw_response_wrapper(resource.report_milestone)
        self.delete_milestone = to_raw_response_wrapper(resource.delete_milestone)
