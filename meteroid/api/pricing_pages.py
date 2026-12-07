# this file is @generated
"""Pricing pages API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    PricingPage,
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


class AsyncPricingPages(ApiBaseAsync):
    """Pricing pages API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncPricingPagesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncPricingPagesWithRawResponse(self)

    async def retrieve(
        self,
        family: str,
        *,
        currency: str | None = None,
        option: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PricingPage:
        """Get a pricing page

        The product family's self-serve ladder priced in one currency and one option, card by card.
        A plan is on it once it has a `listing.self_serve_rank` (`PATCH /api/v2/plans/{id}`), a
        published version and is not archived; one with no price in the page's currency is left out,
        unless sales-led. With no plan ranked, `cards` is empty.

        :param currency: A currency the ladder is sold in; the default when left out or not sold in.
        :param option: An option alias of the page's switch; the first when left out or not on it."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/pricing-pages/{family}",
                path_params={
                    "family": family,
                },
                query_params=serialize_query_params(
                    {
                        "currency": currency,
                        "option": option,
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
        return decode_response(response, PricingPage)


class AsyncPricingPagesWithRawResponse:
    """The methods of :class:`AsyncPricingPages`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncPricingPages) -> None:
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)


class PricingPages(ApiBaseSync):
    """Pricing pages API."""

    @property
    def with_raw_response(self) -> PricingPagesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return PricingPagesWithRawResponse(self)

    def retrieve(
        self,
        family: str,
        *,
        currency: str | None = None,
        option: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PricingPage:
        """Get a pricing page

        The product family's self-serve ladder priced in one currency and one option, card by card.
        A plan is on it once it has a `listing.self_serve_rank` (`PATCH /api/v2/plans/{id}`), a
        published version and is not archived; one with no price in the page's currency is left out,
        unless sales-led. With no plan ranked, `cards` is empty.

        :param currency: A currency the ladder is sold in; the default when left out or not sold in.
        :param option: An option alias of the page's switch; the first when left out or not on it."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/pricing-pages/{family}",
                path_params={
                    "family": family,
                },
                query_params=serialize_query_params(
                    {
                        "currency": currency,
                        "option": option,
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
        return decode_response(response, PricingPage)


class PricingPagesWithRawResponse:
    """The methods of :class:`PricingPages`, returning an :class:`APIResponse`."""

    def __init__(self, resource: PricingPages) -> None:
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
