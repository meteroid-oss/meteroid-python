# this file is @generated
"""Credits wallets API."""

from __future__ import annotations

import builtins
import typing as t
from decimal import Decimal

from .. import models as _models
from ..models import (
    AutoTopUpInput,
    UpdateWallet,
    UsageAtZero,
    UsageAtZeroLiteral,
    Wallet,
    WalletCheck,
    WalletList,
)
from ..serialization import UNSET, Unset, to_json_value
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
    serialize_query_params,
)

if t.TYPE_CHECKING:
    from ..models import (
        AutoTopUpInputParam,
    )


class AsyncCreditsWallets(ApiBaseAsync):
    """Credits wallets API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCreditsWalletsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCreditsWalletsWithRawResponse(self)

    async def list(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WalletList:
        """List a customer's wallets

        The customer's credit per currency and credit unit: on account, upcoming, its balance after the
        usage not invoiced yet, with each wallet's alerts and automatic top-up. Credit pays usage from
        when it takes effect: usage of a period that ended before it, back-billed later, stays due
        (back-billed fixed fees are paid)."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/wallets",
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
        return decode_response(response, WalletList)

    async def check(
        self,
        id_or_external_id: str,
        *,
        currency: str | None = None,
        credit_unit: str | None = None,
        product: str | None = None,
        subscription: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WalletCheck:
        """Check a customer's wallet

        Plan feature.

        Whether the customer's prepaid credit still covers them, net of uninvoiced usage. Refuses
        only when usage stops at zero credit; otherwise `exhausted` flags an empty balance. Pass
        `subscription` if the customer has several: credit is per subscription. Lags usage by up to
        a minute (seconds near zero) and is cached a second: gate access with it, never bill from it.

        :param currency: An ISO 4217 currency; the customer's own when neither it nor `credit_unit` is sent.
        :param credit_unit: Checks the wallet of this credit unit (its code) instead of a currency.
        :param product: Checks only the credit that can pay for this product (code or id): credit not restricted to products, and credit restricted to it.
        :param subscription: Checks only the credit this subscription (id or external id) can spend, net of its own usage no credit pays: `allowed` is then the decision the access gate makes for that subscription's usage."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/wallets/check",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "currency": currency,
                        "credit_unit": credit_unit,
                        "product": product,
                        "subscription": subscription,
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
        return decode_response(response, WalletCheck)

    async def retrieve(
        self,
        id_or_external_id: str,
        wallet: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Wallet:
        """Get a customer's wallet

        The customer's credit in one currency or credit unit, as its wallets list it. The customer's
        own currency always has one, even empty; another currency or credit unit has one once credit
        was granted, bought or configured in it."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/wallets/{wallet}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "wallet": wallet,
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
        return decode_response(response, Wallet)

    async def update(
        self,
        id_or_external_id: str,
        wallet: str,
        *,
        auto_top_up: AutoTopUpInput | AutoTopUpInputParam | None | Unset = UNSET,
        low_balance_thresholds: builtins.list[int] | None | Unset = UNSET,
        unit_price: Decimal | None | Unset = UNSET,
        usage_at_zero: UsageAtZero | UsageAtZeroLiteral | str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Wallet:
        """Configure a wallet

        A merge patch of the settings of the customer's wallet in a currency or a credit unit: whether
        usage stops once its credit is used up, the balances alerting, its automatic top-up and agreed
        price per credit. Opens the wallet when it does not exist yet.

        :param auto_top_up: The terms of its automatic top-up, replaced whole; `null` turns it off and removes them.
        :param low_balance_thresholds: Ascending, distinct, non-negative, at most 5.
        :param unit_price: Credit unit wallets: a decimal string, in major units of the customer's currency.
        :param usage_at_zero: What the customer's usage does once the credit runs out."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/customers/{id_or_external_id}/wallets/{wallet}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "wallet": wallet,
                },
                json_body=to_json_value(
                    UpdateWallet(
                        auto_top_up=auto_top_up,
                        low_balance_thresholds=low_balance_thresholds,
                        unit_price=unit_price,
                        usage_at_zero=usage_at_zero,
                    ),
                    UpdateWallet,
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
        return decode_response(response, Wallet)


class AsyncCreditsWalletsWithRawResponse:
    """The methods of :class:`AsyncCreditsWallets`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCreditsWallets) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.check = async_to_raw_response_wrapper(resource.check)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)


class CreditsWallets(ApiBaseSync):
    """Credits wallets API."""

    @property
    def with_raw_response(self) -> CreditsWalletsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CreditsWalletsWithRawResponse(self)

    def list(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WalletList:
        """List a customer's wallets

        The customer's credit per currency and credit unit: on account, upcoming, its balance after the
        usage not invoiced yet, with each wallet's alerts and automatic top-up. Credit pays usage from
        when it takes effect: usage of a period that ended before it, back-billed later, stays due
        (back-billed fixed fees are paid)."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/wallets",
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
        return decode_response(response, WalletList)

    def check(
        self,
        id_or_external_id: str,
        *,
        currency: str | None = None,
        credit_unit: str | None = None,
        product: str | None = None,
        subscription: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WalletCheck:
        """Check a customer's wallet

        Plan feature.

        Whether the customer's prepaid credit still covers them, net of uninvoiced usage. Refuses
        only when usage stops at zero credit; otherwise `exhausted` flags an empty balance. Pass
        `subscription` if the customer has several: credit is per subscription. Lags usage by up to
        a minute (seconds near zero) and is cached a second: gate access with it, never bill from it.

        :param currency: An ISO 4217 currency; the customer's own when neither it nor `credit_unit` is sent.
        :param credit_unit: Checks the wallet of this credit unit (its code) instead of a currency.
        :param product: Checks only the credit that can pay for this product (code or id): credit not restricted to products, and credit restricted to it.
        :param subscription: Checks only the credit this subscription (id or external id) can spend, net of its own usage no credit pays: `allowed` is then the decision the access gate makes for that subscription's usage."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/wallets/check",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                query_params=serialize_query_params(
                    {
                        "currency": currency,
                        "credit_unit": credit_unit,
                        "product": product,
                        "subscription": subscription,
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
        return decode_response(response, WalletCheck)

    def retrieve(
        self,
        id_or_external_id: str,
        wallet: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Wallet:
        """Get a customer's wallet

        The customer's credit in one currency or credit unit, as its wallets list it. The customer's
        own currency always has one, even empty; another currency or credit unit has one once credit
        was granted, bought or configured in it."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/wallets/{wallet}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "wallet": wallet,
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
        return decode_response(response, Wallet)

    def update(
        self,
        id_or_external_id: str,
        wallet: str,
        *,
        auto_top_up: AutoTopUpInput | AutoTopUpInputParam | None | Unset = UNSET,
        low_balance_thresholds: builtins.list[int] | None | Unset = UNSET,
        unit_price: Decimal | None | Unset = UNSET,
        usage_at_zero: UsageAtZero | UsageAtZeroLiteral | str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Wallet:
        """Configure a wallet

        A merge patch of the settings of the customer's wallet in a currency or a credit unit: whether
        usage stops once its credit is used up, the balances alerting, its automatic top-up and agreed
        price per credit. Opens the wallet when it does not exist yet.

        :param auto_top_up: The terms of its automatic top-up, replaced whole; `null` turns it off and removes them.
        :param low_balance_thresholds: Ascending, distinct, non-negative, at most 5.
        :param unit_price: Credit unit wallets: a decimal string, in major units of the customer's currency.
        :param usage_at_zero: What the customer's usage does once the credit runs out."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/customers/{id_or_external_id}/wallets/{wallet}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                    "wallet": wallet,
                },
                json_body=to_json_value(
                    UpdateWallet(
                        auto_top_up=auto_top_up,
                        low_balance_thresholds=low_balance_thresholds,
                        unit_price=unit_price,
                        usage_at_zero=usage_at_zero,
                    ),
                    UpdateWallet,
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
        return decode_response(response, Wallet)


class CreditsWalletsWithRawResponse:
    """The methods of :class:`CreditsWallets`, returning an :class:`APIResponse`."""

    def __init__(self, resource: CreditsWallets) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.check = to_raw_response_wrapper(resource.check)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
