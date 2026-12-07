# this file is @generated
"""Subscriptions levels API."""

from __future__ import annotations

import typing as t
from decimal import Decimal

from .. import models as _models
from ..models import (
    ChangeLevel,
    ChangePreview,
    ChangeResult,
    When,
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
)

if t.TYPE_CHECKING:
    from ..models import (
        WhenParam,
    )


class AsyncSubscriptionsLevels(ApiBaseAsync):
    """Subscriptions levels API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncSubscriptionsLevelsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncSubscriptionsLevelsWithRawResponse(self)

    async def update(
        self,
        id_or_external_id: str,
        product: str,
        *,
        included: Decimal,
        idempotency_key: str,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """Change a level

        Moves a usage-levels charge, named by its product, to another of its levels (`included`): a
        higher level applies at once, prorated; a lower one at the period's end. An `Idempotency-Key`
        is required.

        :param included: The usage the level includes, one of the charge's levels.
        :param when: A higher level applies `immediate`, a lower one at `period_end`; checked when sent, and as the direction says when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/levels/{product}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "product": product,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ChangeLevel(
                        included=included,
                        when=when,
                    ),
                    ChangeLevel,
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
        return decode_response(response, ChangeResult)

    async def preview(
        self,
        id_or_external_id: str,
        product: str,
        *,
        included: Decimal,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangePreview:
        """Preview a level change

        What moving a usage-levels charge, named by its product, to another of its levels
        (`included`) would bill and leave, nothing written. Without `when` a higher level applies at
        once and a lower one at the period's end; a higher level at `period_end` or a lower one
        `immediate` is refused (`422 when_refused`). No `Idempotency-Key` is taken.

        :param included: The usage the level includes, one of the charge's levels.
        :param when: A higher level applies `immediate`, a lower one at `period_end`; checked when sent, and as the direction says when left out."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/levels/{product}/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "product": product,
                },
                json_body=to_json_value(
                    ChangeLevel(
                        included=included,
                        when=when,
                    ),
                    ChangeLevel,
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
        return decode_response(response, ChangePreview)


class AsyncSubscriptionsLevelsWithRawResponse:
    """The methods of :class:`AsyncSubscriptionsLevels`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncSubscriptionsLevels) -> None:
        self.update = async_to_raw_response_wrapper(resource.update)
        self.preview = async_to_raw_response_wrapper(resource.preview)


class SubscriptionsLevels(ApiBaseSync):
    """Subscriptions levels API."""

    @property
    def with_raw_response(self) -> SubscriptionsLevelsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return SubscriptionsLevelsWithRawResponse(self)

    def update(
        self,
        id_or_external_id: str,
        product: str,
        *,
        included: Decimal,
        idempotency_key: str,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """Change a level

        Moves a usage-levels charge, named by its product, to another of its levels (`included`): a
        higher level applies at once, prorated; a lower one at the period's end. An `Idempotency-Key`
        is required.

        :param included: The usage the level includes, one of the charge's levels.
        :param when: A higher level applies `immediate`, a lower one at `period_end`; checked when sent, and as the direction says when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/levels/{product}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "product": product,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ChangeLevel(
                        included=included,
                        when=when,
                    ),
                    ChangeLevel,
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
        return decode_response(response, ChangeResult)

    def preview(
        self,
        id_or_external_id: str,
        product: str,
        *,
        included: Decimal,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangePreview:
        """Preview a level change

        What moving a usage-levels charge, named by its product, to another of its levels
        (`included`) would bill and leave, nothing written. Without `when` a higher level applies at
        once and a lower one at the period's end; a higher level at `period_end` or a lower one
        `immediate` is refused (`422 when_refused`). No `Idempotency-Key` is taken.

        :param included: The usage the level includes, one of the charge's levels.
        :param when: A higher level applies `immediate`, a lower one at `period_end`; checked when sent, and as the direction says when left out."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/levels/{product}/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "product": product,
                },
                json_body=to_json_value(
                    ChangeLevel(
                        included=included,
                        when=when,
                    ),
                    ChangeLevel,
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
        return decode_response(response, ChangePreview)


class SubscriptionsLevelsWithRawResponse:
    """The methods of :class:`SubscriptionsLevels`, returning an :class:`APIResponse`."""

    def __init__(self, resource: SubscriptionsLevels) -> None:
        self.update = to_raw_response_wrapper(resource.update)
        self.preview = to_raw_response_wrapper(resource.preview)
