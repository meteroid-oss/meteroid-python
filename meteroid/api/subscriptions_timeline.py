# this file is @generated
"""Subscriptions timeline API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    Timeline,
    TimelineEdit,
    TimelineOp,
    TimelinePreview,
)
from ..serialization import UNSET, Unset, to_json_value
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
        TimelineOpParam,
    )


class AsyncSubscriptionsTimeline(ApiBaseAsync):
    """Subscriptions timeline API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncSubscriptionsTimelineWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncSubscriptionsTimelineWithRawResponse(self)

    async def retrieve(
        self,
        id_or_external_id: str,
        *,
        months: int | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Timeline:
        """Get a subscription's timeline

        Plan feature.

        Its phases, dated add-ons and discounts, its contract term, and the invoices its facts bill
        over the next months. A subscription created with phases (its own, its quote's or its plan's
        template) lists each of them in order, the one at offset 0 included: from the billing start
        (the trial's end when there is one), with its label and every charge price and seat floor it
        stated.

        :param months: How far the projection reads, 1 to 60 months; 12 by default."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/timeline",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "months": months,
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
        return decode_response(response, Timeline)

    async def edit(
        self,
        id_or_external_id: str,
        *,
        ops: t.Sequence[TimelineOp | TimelineOpParam],
        months: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Timeline:
        """Edit a subscription's timeline

        Plan feature.

        Applies the edits in order in one transaction: all of them or none. Phases start on renewals
        (any day when prorated); a phase already started is never rewritten. An `Idempotency-Key` is
        required: an edit adding an add-on would add it twice on a retry. Once applied, an edit whose
        timeline cannot be read back answers `202`.

        :param months: How far the projection of a preview reads, 1 to 60 months; 12 by default.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/timeline",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    TimelineEdit(
                        months=months,
                        ops=ops,
                    ),
                    TimelineEdit,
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
        return decode_response(response, Timeline)

    async def preview(
        self,
        id_or_external_id: str,
        *,
        ops: t.Sequence[TimelineOp | TimelineOpParam],
        months: int | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> TimelinePreview:
        """Preview a timeline edit

        Plan feature.

        What the subscription would bill with the edit applied; nothing is written. Refused as the
        edit would be.

        :param months: How far the projection of a preview reads, 1 to 60 months; 12 by default."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/timeline/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    TimelineEdit(
                        months=months,
                        ops=ops,
                    ),
                    TimelineEdit,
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
        return decode_response(response, TimelinePreview)


class AsyncSubscriptionsTimelineWithRawResponse:
    """The methods of :class:`AsyncSubscriptionsTimeline`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncSubscriptionsTimeline) -> None:
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.edit = async_to_raw_response_wrapper(resource.edit)
        self.preview = async_to_raw_response_wrapper(resource.preview)


class SubscriptionsTimeline(ApiBaseSync):
    """Subscriptions timeline API."""

    @property
    def with_raw_response(self) -> SubscriptionsTimelineWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return SubscriptionsTimelineWithRawResponse(self)

    def retrieve(
        self,
        id_or_external_id: str,
        *,
        months: int | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Timeline:
        """Get a subscription's timeline

        Plan feature.

        Its phases, dated add-ons and discounts, its contract term, and the invoices its facts bill
        over the next months. A subscription created with phases (its own, its quote's or its plan's
        template) lists each of them in order, the one at offset 0 included: from the billing start
        (the trial's end when there is one), with its label and every charge price and seat floor it
        stated.

        :param months: How far the projection reads, 1 to 60 months; 12 by default."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/timeline",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "months": months,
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
        return decode_response(response, Timeline)

    def edit(
        self,
        id_or_external_id: str,
        *,
        ops: t.Sequence[TimelineOp | TimelineOpParam],
        months: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Timeline:
        """Edit a subscription's timeline

        Plan feature.

        Applies the edits in order in one transaction: all of them or none. Phases start on renewals
        (any day when prorated); a phase already started is never rewritten. An `Idempotency-Key` is
        required: an edit adding an add-on would add it twice on a retry. Once applied, an edit whose
        timeline cannot be read back answers `202`.

        :param months: How far the projection of a preview reads, 1 to 60 months; 12 by default.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/timeline",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    TimelineEdit(
                        months=months,
                        ops=ops,
                    ),
                    TimelineEdit,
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
        return decode_response(response, Timeline)

    def preview(
        self,
        id_or_external_id: str,
        *,
        ops: t.Sequence[TimelineOp | TimelineOpParam],
        months: int | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> TimelinePreview:
        """Preview a timeline edit

        Plan feature.

        What the subscription would bill with the edit applied; nothing is written. Refused as the
        edit would be.

        :param months: How far the projection of a preview reads, 1 to 60 months; 12 by default."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/timeline/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    TimelineEdit(
                        months=months,
                        ops=ops,
                    ),
                    TimelineEdit,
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
        return decode_response(response, TimelinePreview)


class SubscriptionsTimelineWithRawResponse:
    """The methods of :class:`SubscriptionsTimeline`, returning an :class:`APIResponse`."""

    def __init__(self, resource: SubscriptionsTimeline) -> None:
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.edit = to_raw_response_wrapper(resource.edit)
        self.preview = to_raw_response_wrapper(resource.preview)
