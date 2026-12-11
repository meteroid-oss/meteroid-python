# this file is @generated
"""Feature requests API."""

from __future__ import annotations

import builtins
import typing as t

from .. import models as _models
from ..models import (
    AcceptFeatureRequest,
    CreateFeatureRequest,
    CreateFeatureRequestItem,
    DeclineFeatureRequest,
    FeatureRequest,
    FeatureRequestGrantInput,
    FeatureRequestList,
    FeatureRequestStatus,
    NotifyCustomer,
    Order,
    OrderLiteral,
    ResourceName,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncFeatureRequestsListPage,
    FeatureRequestsListPage,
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
        CreateFeatureRequestItemParam,
        FeatureRequestGrantInputParam,
        NotifyCustomerParam,
        ResourceNameParam,
    )


class AsyncFeatureRequests(ApiBaseAsync):
    """Feature requests API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncFeatureRequestsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncFeatureRequestsWithRawResponse(self)

    def list(
        self,
        *,
        status: builtins.list[FeatureRequestStatus] | None = None,
        customer: str | None = None,
        feature: str | None = None,
        plan: str | None = None,
        add_on: str | None = None,
        product: str | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[FeatureRequest, AsyncFeatureRequestsListPage]:
        """List feature requests

        Plan feature.

        Newest first unless `order=asc`; filter by status, customer or feature.

        :param status: Only those in one of these statuses: repeat the parameter for several.
        :param customer: Only the customer's (id or external id).
        :param feature: Only those asking for this feature (code or id).
        :param plan: Only those asking for this plan (code or id).
        :param add_on: Only those asking for this add-on (code or id).
        :param product: Only those asking for this product (code or id).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> FeatureRequestList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/feature-requests",
                    query_params=serialize_query_params(
                        {
                            "status": status,
                            "customer": customer,
                            "feature": feature,
                            "plan": plan,
                            "add_on": add_on,
                            "product": product,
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
            return decode_response(response, FeatureRequestList)

        paging = CursorPaging[FeatureRequestList, FeatureRequest](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncFeatureRequestsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        customer: str,
        items: t.Sequence[CreateFeatureRequestItem | CreateFeatureRequestItemParam],
        message: str | None | Unset = UNSET,
        requested_by: str | None | Unset = UNSET,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        subscription: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> FeatureRequest:
        """Create a feature request

        Plan feature.

        A customer asks for features (access, a trial with `trial_days`, or more of a limit with
        `value`), a plan, an add-on or a product. It lands on the customer, open, and sends
        `feature_request.created`.

        :param customer: The customer, by id or external id.
        :param items: 1 to 20 things asked for, each once.
        :param requested_by: Who asked (an email or a name).
        :param resource: One of the customer's stored resources the request is about.
        :param subscription: One of the customer's subscriptions the request is about, by id or external id.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/feature-requests",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateFeatureRequest(
                        customer=customer,
                        items=items,
                        message=message,
                        requested_by=requested_by,
                        resource=resource,
                        subscription=subscription,
                    ),
                    CreateFeatureRequest,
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
        return decode_response(response, FeatureRequest)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> FeatureRequest:
        """Get a feature request

        Plan feature."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/feature-requests/{id}",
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
        return decode_response(response, FeatureRequest)

    async def accept(
        self,
        id: str,
        *,
        grants: t.Sequence[FeatureRequestGrantInput | FeatureRequestGrantInputParam]
        | None
        | Unset = UNSET,
        note: str | None | Unset = UNSET,
        notify_customer: NotifyCustomer | NotifyCustomerParam | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> FeatureRequest:
        """Accept a feature request

        Plan feature.

        Grants a customer override per feature in `grants` (every feature as asked when left out)
        and sends `feature_request.resolved`. The customer is emailed only with `notify_customer`.

        :param grants: The overrides to grant. Left out, every feature as asked (a plan, an add-on or a product asked for is handled outside the request); `[]` grants none (an upgrade answers it).
        :param note: An internal note, never shown to the customer.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/feature-requests/{id}/accept",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    AcceptFeatureRequest(
                        grants=grants,
                        note=note,
                        notify_customer=notify_customer,
                    ),
                    AcceptFeatureRequest,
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
        return decode_response(response, FeatureRequest)

    async def decline(
        self,
        id: str,
        *,
        note: str | None | Unset = UNSET,
        notify_customer: NotifyCustomer | NotifyCustomerParam | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> FeatureRequest:
        """Decline a feature request

        Plan feature.

        Sends `feature_request.resolved`. The customer is emailed only with `notify_customer`.

        :param note: An internal note, never shown to the customer.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/feature-requests/{id}/decline",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    DeclineFeatureRequest(
                        note=note,
                        notify_customer=notify_customer,
                    ),
                    DeclineFeatureRequest,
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
        return decode_response(response, FeatureRequest)


class AsyncFeatureRequestsWithRawResponse:
    """The methods of :class:`AsyncFeatureRequests`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncFeatureRequests) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.accept = async_to_raw_response_wrapper(resource.accept)
        self.decline = async_to_raw_response_wrapper(resource.decline)


class FeatureRequests(ApiBaseSync):
    """Feature requests API."""

    @property
    def with_raw_response(self) -> FeatureRequestsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return FeatureRequestsWithRawResponse(self)

    def list(
        self,
        *,
        status: builtins.list[FeatureRequestStatus] | None = None,
        customer: str | None = None,
        feature: str | None = None,
        plan: str | None = None,
        add_on: str | None = None,
        product: str | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> FeatureRequestsListPage:
        """List feature requests

        Plan feature.

        Newest first unless `order=asc`; filter by status, customer or feature.

        :param status: Only those in one of these statuses: repeat the parameter for several.
        :param customer: Only the customer's (id or external id).
        :param feature: Only those asking for this feature (code or id).
        :param plan: Only those asking for this plan (code or id).
        :param add_on: Only those asking for this add-on (code or id).
        :param product: Only those asking for this product (code or id).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> FeatureRequestList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/feature-requests",
                    query_params=serialize_query_params(
                        {
                            "status": status,
                            "customer": customer,
                            "feature": feature,
                            "plan": plan,
                            "add_on": add_on,
                            "product": product,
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
            return decode_response(response, FeatureRequestList)

        paging = CursorPaging[FeatureRequestList, FeatureRequest](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return FeatureRequestsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        customer: str,
        items: t.Sequence[CreateFeatureRequestItem | CreateFeatureRequestItemParam],
        message: str | None | Unset = UNSET,
        requested_by: str | None | Unset = UNSET,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        subscription: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> FeatureRequest:
        """Create a feature request

        Plan feature.

        A customer asks for features (access, a trial with `trial_days`, or more of a limit with
        `value`), a plan, an add-on or a product. It lands on the customer, open, and sends
        `feature_request.created`.

        :param customer: The customer, by id or external id.
        :param items: 1 to 20 things asked for, each once.
        :param requested_by: Who asked (an email or a name).
        :param resource: One of the customer's stored resources the request is about.
        :param subscription: One of the customer's subscriptions the request is about, by id or external id.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/feature-requests",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateFeatureRequest(
                        customer=customer,
                        items=items,
                        message=message,
                        requested_by=requested_by,
                        resource=resource,
                        subscription=subscription,
                    ),
                    CreateFeatureRequest,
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
        return decode_response(response, FeatureRequest)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> FeatureRequest:
        """Get a feature request

        Plan feature."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/feature-requests/{id}",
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
        return decode_response(response, FeatureRequest)

    def accept(
        self,
        id: str,
        *,
        grants: t.Sequence[FeatureRequestGrantInput | FeatureRequestGrantInputParam]
        | None
        | Unset = UNSET,
        note: str | None | Unset = UNSET,
        notify_customer: NotifyCustomer | NotifyCustomerParam | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> FeatureRequest:
        """Accept a feature request

        Plan feature.

        Grants a customer override per feature in `grants` (every feature as asked when left out)
        and sends `feature_request.resolved`. The customer is emailed only with `notify_customer`.

        :param grants: The overrides to grant. Left out, every feature as asked (a plan, an add-on or a product asked for is handled outside the request); `[]` grants none (an upgrade answers it).
        :param note: An internal note, never shown to the customer.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/feature-requests/{id}/accept",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    AcceptFeatureRequest(
                        grants=grants,
                        note=note,
                        notify_customer=notify_customer,
                    ),
                    AcceptFeatureRequest,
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
        return decode_response(response, FeatureRequest)

    def decline(
        self,
        id: str,
        *,
        note: str | None | Unset = UNSET,
        notify_customer: NotifyCustomer | NotifyCustomerParam | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> FeatureRequest:
        """Decline a feature request

        Plan feature.

        Sends `feature_request.resolved`. The customer is emailed only with `notify_customer`.

        :param note: An internal note, never shown to the customer.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/feature-requests/{id}/decline",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    DeclineFeatureRequest(
                        note=note,
                        notify_customer=notify_customer,
                    ),
                    DeclineFeatureRequest,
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
        return decode_response(response, FeatureRequest)


class FeatureRequestsWithRawResponse:
    """The methods of :class:`FeatureRequests`, returning an :class:`APIResponse`."""

    def __init__(self, resource: FeatureRequests) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.accept = to_raw_response_wrapper(resource.accept)
        self.decline = to_raw_response_wrapper(resource.decline)
