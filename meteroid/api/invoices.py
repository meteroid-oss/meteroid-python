# this file is @generated
"""Invoices API."""

from __future__ import annotations

import builtins
import functools
import typing as t
from datetime import date, datetime

from .. import models as _models
from ..models import (
    CreateInvoice,
    Invoice,
    InvoiceLineInput,
    InvoiceList,
    InvoicePaymentLink,
    InvoiceStatus,
    MarkPaid,
    NewInvoiceStatus,
    NewInvoiceStatusLiteral,
    Order,
    OrderLiteral,
    PaymentStatus,
    UpdateInvoice,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncInvoicesListPage,
    InvoicesListPage,
)
from ._pagination import (
    AsyncPaginator,
    CursorPaging,
)
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from ._streaming import (
    AsyncBinaryResponse,
    BinaryResponse,
)
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
    header_value,
    serialize_query_params,
)
from .invoices_payments import (
    AsyncInvoicesPayments,
    AsyncInvoicesPaymentsWithRawResponse,
    InvoicesPayments,
    InvoicesPaymentsWithRawResponse,
)

if t.TYPE_CHECKING:
    from ..models import (
        InvoiceLineInputParam,
    )


class AsyncInvoices(ApiBaseAsync):
    """Invoices API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncInvoicesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncInvoicesWithRawResponse(self)

    @functools.cached_property
    def payments(self) -> AsyncInvoicesPayments:
        """The payments API."""
        return AsyncInvoicesPayments(self._cfg, self._httpx_client)

    def list(
        self,
        *,
        customer: str | None = None,
        subscription: str | None = None,
        status: builtins.list[InvoiceStatus] | None = None,
        payment_status: builtins.list[PaymentStatus] | None = None,
        currency: str | None = None,
        issued_after: datetime | None = None,
        updated_after: datetime | None = None,
        created_after: datetime | None = None,
        created_before: datetime | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Invoice, AsyncInvoicesListPage]:
        """List invoices

        The tenant's invoices, newest first unless `order=asc`, paged by cursor, without what is read
        on a single one (lines, payments, credit notes). An invoice merged into a consolidated one is listed under
        its subscription only.

        :param customer: Only this customer's: its id or external id.
        :param subscription: Only this subscription's, by id or external id; with the consolidated invoices its drafts were merged into.
        :param status: Only those in one of these statuses: repeat the parameter for several (`?status=draft&status=finalized`).
        :param payment_status: Only those in one of these payment statuses; repeat the parameter for several.
        :param currency: ISO 4217, like `EUR`.
        :param issued_after: Only those finalized after this moment (RFC 3339).
        :param updated_after: Only those whose `updated_at` is after this moment (RFC 3339): created or changed since, a draft's every edit included. A change can commit under a time earlier than one already read: ask from the latest `updated_at` read minus 5 minutes, and skip what reads again unchanged.
        :param created_after: Only those created after this moment (RFC 3339).
        :param created_before: Only those created before this moment (RFC 3339).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> InvoiceList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/invoices",
                    query_params=serialize_query_params(
                        {
                            "customer": customer,
                            "subscription": subscription,
                            "status": status,
                            "payment_status": payment_status,
                            "currency": currency,
                            "issued_after": issued_after,
                            "updated_after": updated_after,
                            "created_after": created_after,
                            "created_before": created_before,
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
            return decode_response(response, InvoiceList)

        paging = CursorPaging[InvoiceList, Invoice](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncInvoicesListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        customer: str,
        lines: t.Sequence[InvoiceLineInput | InvoiceLineInputParam],
        idempotency_key: str,
        currency: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        due_date: date | None | Unset = UNSET,
        invoice_date: date | None | Unset = UNSET,
        memo: str | None | Unset = UNSET,
        purchase_order: str | None | Unset = UNSET,
        status: NewInvoiceStatus | NewInvoiceStatusLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Create a one-off invoice

        An invoice written by hand to a customer, beside any subscription: its lines priced as
        `quantity × unit_price`, each taxed at its `tax_rate`, totalled by the store as the dashboard's
        editor prices them. A draft unless `status: finalized`, which issues it at once. An
        `Idempotency-Key` is required: a retry never bills twice.

        :param currency: ISO 4217; the customer's when left out.
        :param custom_properties: Validated against the tenant's invoice custom property definitions.
        :param customer: The customer's id or external id.
        :param due_date: Its net terms from the day it is issued when left out.
        :param invoice_date: Today when left out.
        :param lines: One at least, each with its `name`, `quantity` and `unit_price` (no `id`).
        :param memo: A note printed on the invoice.
        :param purchase_order: The customer's purchase order number, printed on the invoice.
        :param status: `draft` by default.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateInvoice(
                        currency=currency,
                        custom_properties=custom_properties,
                        customer=customer,
                        due_date=due_date,
                        invoice_date=invoice_date,
                        lines=lines,
                        memo=memo,
                        purchase_order=purchase_order,
                        status=status,
                    ),
                    CreateInvoice,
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
        return decode_response(response, Invoice)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Get an invoice

        With its lines as they were billed (tiers, packages, dimension rates and levels as
        sublines), its taxes, coupons, payments and credit notes. A draft reads as it would be issued
        today."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/invoices/{id}",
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
        return decode_response(response, Invoice)

    async def update(
        self,
        id: str,
        *,
        auto_collection: bool | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        due_date: date | None | Unset = UNSET,
        lines: t.Sequence[InvoiceLineInput | InvoiceLineInputParam]
        | None
        | Unset = UNSET,
        memo: str | None | Unset = UNSET,
        purchase_order: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Update an invoice

        A JSON merge patch. Custom properties change at any status, `auto_collection` on a draft or
        an unpaid issued invoice. On a draft, the lines, memo, purchase order and due date change too:
        `lines` is the whole list, kept lines named by `id`, each priced as `quantity × unit_price`.
        The draft then finalizes from these lines, no longer from usage. Refused while a payment of
        the draft is in progress, and on a draft billing usage in credits.

        :param auto_collection: A draft's or an unpaid issued invoice's. `false`: no automatic charge is made, neither its first nor a retry; set back to `true`, its next attempt is planned as the dunning policy would have.
        :param custom_properties: Merged into the invoice's: a key sent `null` is removed. Validated against the tenant's invoice custom property definitions.
        :param due_date: A draft's; `null`: its net terms from the day it is issued.
        :param lines: A draft's lines, all of them (a list replaces): a line kept is named by its `id`, a line left out is removed, a line without an `id` is added. The draft then finalizes from these lines as written, no longer priced again from the usage.
        :param memo: A draft's; `null` clears it.
        :param purchase_order: A draft's; `null` clears it."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/invoices/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateInvoice(
                        auto_collection=auto_collection,
                        custom_properties=custom_properties,
                        due_date=due_date,
                        lines=lines,
                        memo=memo,
                        purchase_order=purchase_order,
                    ),
                    UpdateInvoice,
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
        return decode_response(response, Invoice)

    async def finalize(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Finalize a draft

        Issues it now: priced a last time, numbered, dated, then sent and collected as its
        subscription or customer says. Its PDF follows shortly (`files.pdf`).

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/finalize",
                path_params={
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
        return decode_response(response, Invoice)

    async def mark_paid(
        self,
        id: str,
        *,
        paid_at: datetime | None | Unset = UNSET,
        reference: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Mark an invoice paid

        Records the whole amount due as received outside Meteroid (a transfer, a check): the invoice
        is paid, a written-off one `finalized` again. A part of it is recorded with `POST …/payments`.

        :param paid_at: When it was received, at most a day ahead; now when left out.
        :param reference: The transfer's reference.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/mark-paid",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    MarkPaid(
                        paid_at=paid_at,
                        reference=reference,
                    ),
                    MarkPaid,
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
        return decode_response(response, Invoice)

    async def mark_uncollectible(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Mark an invoice uncollectible

        Writes off an issued invoice and stops its reminders. Marking it again changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/mark-uncollectible",
                path_params={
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
        return decode_response(response, Invoice)

    async def create_payment_link(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> InvoicePaymentLink:
        """Issue a payment link

        The hosted page where the customer pays an issued, unpaid invoice, as in its email and PDF.
        Refused for a draft, void or written-off invoice (`invoice_not_finalized`), and for one
        paid, carried forward or consolidated (`conflict`). Safe to retry: it returns the same link
        while it lasts."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/payment-link",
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
        return decode_response(response, InvoicePaymentLink)

    async def download_pdf(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncBinaryResponse:
        """Download an invoice's PDF

        `404` until it is generated, shortly after the invoice is issued: see `files.pdf`."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/invoices/{id}/pdf",
                path_params={
                    "id": id,
                },
                binary=True,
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
        return AsyncBinaryResponse(response)

    async def refresh(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Refresh a draft

        Prices the draft again against the usage, credits, coupons and tax as they are now (drafts are
        also refreshed in the background; this forces it, after late events for instance). A one-off
        draft keeps its lines as written: its customer details (unless overridden), its tax (by the
        customer's tax status) and its totals are computed again. Refused while a payment of it is in
        progress, or once it is merged into a consolidated invoice.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/refresh",
                path_params={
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
        return decode_response(response, Invoice)

    async def void(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Void an invoice

        Cancels an issued invoice: nothing more is collected on it, and what it billed is given back
        as the store voids it (credit it granted lapses).

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/void",
                path_params={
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
        return decode_response(response, Invoice)

    async def download_xml(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncBinaryResponse:
        """Download an invoice's e-invoice

        The structured e-invoice (EN 16931 XML) issued with it; for Factur-X, the same XML is in the
        PDF. `404` when e-invoicing is off or the invoice could not be issued as one: see
        `einvoicing_status`."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/invoices/{id}/xml",
                path_params={
                    "id": id,
                },
                binary=True,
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
        return AsyncBinaryResponse(response)


class AsyncInvoicesWithRawResponse:
    """The methods of :class:`AsyncInvoices`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncInvoices) -> None:
        self._resource = resource
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.finalize = async_to_raw_response_wrapper(resource.finalize)
        self.mark_paid = async_to_raw_response_wrapper(resource.mark_paid)
        self.mark_uncollectible = async_to_raw_response_wrapper(
            resource.mark_uncollectible
        )
        self.create_payment_link = async_to_raw_response_wrapper(
            resource.create_payment_link
        )
        self.download_pdf = async_to_raw_response_wrapper(resource.download_pdf)
        self.refresh = async_to_raw_response_wrapper(resource.refresh)
        self.void = async_to_raw_response_wrapper(resource.void)
        self.download_xml = async_to_raw_response_wrapper(resource.download_xml)

    @property
    def payments(self) -> AsyncInvoicesPaymentsWithRawResponse:
        """The payments API."""
        return AsyncInvoicesPaymentsWithRawResponse(self._resource.payments)


class Invoices(ApiBaseSync):
    """Invoices API."""

    @property
    def with_raw_response(self) -> InvoicesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return InvoicesWithRawResponse(self)

    @functools.cached_property
    def payments(self) -> InvoicesPayments:
        """The payments API."""
        return InvoicesPayments(self._cfg, self._httpx_client)

    def list(
        self,
        *,
        customer: str | None = None,
        subscription: str | None = None,
        status: builtins.list[InvoiceStatus] | None = None,
        payment_status: builtins.list[PaymentStatus] | None = None,
        currency: str | None = None,
        issued_after: datetime | None = None,
        updated_after: datetime | None = None,
        created_after: datetime | None = None,
        created_before: datetime | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> InvoicesListPage:
        """List invoices

        The tenant's invoices, newest first unless `order=asc`, paged by cursor, without what is read
        on a single one (lines, payments, credit notes). An invoice merged into a consolidated one is listed under
        its subscription only.

        :param customer: Only this customer's: its id or external id.
        :param subscription: Only this subscription's, by id or external id; with the consolidated invoices its drafts were merged into.
        :param status: Only those in one of these statuses: repeat the parameter for several (`?status=draft&status=finalized`).
        :param payment_status: Only those in one of these payment statuses; repeat the parameter for several.
        :param currency: ISO 4217, like `EUR`.
        :param issued_after: Only those finalized after this moment (RFC 3339).
        :param updated_after: Only those whose `updated_at` is after this moment (RFC 3339): created or changed since, a draft's every edit included. A change can commit under a time earlier than one already read: ask from the latest `updated_at` read minus 5 minutes, and skip what reads again unchanged.
        :param created_after: Only those created after this moment (RFC 3339).
        :param created_before: Only those created before this moment (RFC 3339).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> InvoiceList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/invoices",
                    query_params=serialize_query_params(
                        {
                            "customer": customer,
                            "subscription": subscription,
                            "status": status,
                            "payment_status": payment_status,
                            "currency": currency,
                            "issued_after": issued_after,
                            "updated_after": updated_after,
                            "created_after": created_after,
                            "created_before": created_before,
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
            return decode_response(response, InvoiceList)

        paging = CursorPaging[InvoiceList, Invoice](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return InvoicesListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        customer: str,
        lines: t.Sequence[InvoiceLineInput | InvoiceLineInputParam],
        idempotency_key: str,
        currency: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        due_date: date | None | Unset = UNSET,
        invoice_date: date | None | Unset = UNSET,
        memo: str | None | Unset = UNSET,
        purchase_order: str | None | Unset = UNSET,
        status: NewInvoiceStatus | NewInvoiceStatusLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Create a one-off invoice

        An invoice written by hand to a customer, beside any subscription: its lines priced as
        `quantity × unit_price`, each taxed at its `tax_rate`, totalled by the store as the dashboard's
        editor prices them. A draft unless `status: finalized`, which issues it at once. An
        `Idempotency-Key` is required: a retry never bills twice.

        :param currency: ISO 4217; the customer's when left out.
        :param custom_properties: Validated against the tenant's invoice custom property definitions.
        :param customer: The customer's id or external id.
        :param due_date: Its net terms from the day it is issued when left out.
        :param invoice_date: Today when left out.
        :param lines: One at least, each with its `name`, `quantity` and `unit_price` (no `id`).
        :param memo: A note printed on the invoice.
        :param purchase_order: The customer's purchase order number, printed on the invoice.
        :param status: `draft` by default.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateInvoice(
                        currency=currency,
                        custom_properties=custom_properties,
                        customer=customer,
                        due_date=due_date,
                        invoice_date=invoice_date,
                        lines=lines,
                        memo=memo,
                        purchase_order=purchase_order,
                        status=status,
                    ),
                    CreateInvoice,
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
        return decode_response(response, Invoice)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Get an invoice

        With its lines as they were billed (tiers, packages, dimension rates and levels as
        sublines), its taxes, coupons, payments and credit notes. A draft reads as it would be issued
        today."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/invoices/{id}",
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
        return decode_response(response, Invoice)

    def update(
        self,
        id: str,
        *,
        auto_collection: bool | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        due_date: date | None | Unset = UNSET,
        lines: t.Sequence[InvoiceLineInput | InvoiceLineInputParam]
        | None
        | Unset = UNSET,
        memo: str | None | Unset = UNSET,
        purchase_order: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Update an invoice

        A JSON merge patch. Custom properties change at any status, `auto_collection` on a draft or
        an unpaid issued invoice. On a draft, the lines, memo, purchase order and due date change too:
        `lines` is the whole list, kept lines named by `id`, each priced as `quantity × unit_price`.
        The draft then finalizes from these lines, no longer from usage. Refused while a payment of
        the draft is in progress, and on a draft billing usage in credits.

        :param auto_collection: A draft's or an unpaid issued invoice's. `false`: no automatic charge is made, neither its first nor a retry; set back to `true`, its next attempt is planned as the dunning policy would have.
        :param custom_properties: Merged into the invoice's: a key sent `null` is removed. Validated against the tenant's invoice custom property definitions.
        :param due_date: A draft's; `null`: its net terms from the day it is issued.
        :param lines: A draft's lines, all of them (a list replaces): a line kept is named by its `id`, a line left out is removed, a line without an `id` is added. The draft then finalizes from these lines as written, no longer priced again from the usage.
        :param memo: A draft's; `null` clears it.
        :param purchase_order: A draft's; `null` clears it."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/invoices/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateInvoice(
                        auto_collection=auto_collection,
                        custom_properties=custom_properties,
                        due_date=due_date,
                        lines=lines,
                        memo=memo,
                        purchase_order=purchase_order,
                    ),
                    UpdateInvoice,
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
        return decode_response(response, Invoice)

    def finalize(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Finalize a draft

        Issues it now: priced a last time, numbered, dated, then sent and collected as its
        subscription or customer says. Its PDF follows shortly (`files.pdf`).

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/finalize",
                path_params={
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
        return decode_response(response, Invoice)

    def mark_paid(
        self,
        id: str,
        *,
        paid_at: datetime | None | Unset = UNSET,
        reference: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Mark an invoice paid

        Records the whole amount due as received outside Meteroid (a transfer, a check): the invoice
        is paid, a written-off one `finalized` again. A part of it is recorded with `POST …/payments`.

        :param paid_at: When it was received, at most a day ahead; now when left out.
        :param reference: The transfer's reference.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/mark-paid",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    MarkPaid(
                        paid_at=paid_at,
                        reference=reference,
                    ),
                    MarkPaid,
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
        return decode_response(response, Invoice)

    def mark_uncollectible(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Mark an invoice uncollectible

        Writes off an issued invoice and stops its reminders. Marking it again changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/mark-uncollectible",
                path_params={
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
        return decode_response(response, Invoice)

    def create_payment_link(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> InvoicePaymentLink:
        """Issue a payment link

        The hosted page where the customer pays an issued, unpaid invoice, as in its email and PDF.
        Refused for a draft, void or written-off invoice (`invoice_not_finalized`), and for one
        paid, carried forward or consolidated (`conflict`). Safe to retry: it returns the same link
        while it lasts."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/payment-link",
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
        return decode_response(response, InvoicePaymentLink)

    def download_pdf(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> BinaryResponse:
        """Download an invoice's PDF

        `404` until it is generated, shortly after the invoice is issued: see `files.pdf`."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/invoices/{id}/pdf",
                path_params={
                    "id": id,
                },
                binary=True,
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
        return BinaryResponse(response)

    def refresh(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Refresh a draft

        Prices the draft again against the usage, credits, coupons and tax as they are now (drafts are
        also refreshed in the background; this forces it, after late events for instance). A one-off
        draft keeps its lines as written: its customer details (unless overridden), its tax (by the
        customer's tax status) and its totals are computed again. Refused while a payment of it is in
        progress, or once it is merged into a consolidated invoice.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/refresh",
                path_params={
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
        return decode_response(response, Invoice)

    def void(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Void an invoice

        Cancels an issued invoice: nothing more is collected on it, and what it billed is given back
        as the store voids it (credit it granted lapses).

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/invoices/{id}/void",
                path_params={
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
        return decode_response(response, Invoice)

    def download_xml(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> BinaryResponse:
        """Download an invoice's e-invoice

        The structured e-invoice (EN 16931 XML) issued with it; for Factur-X, the same XML is in the
        PDF. `404` when e-invoicing is off or the invoice could not be issued as one: see
        `einvoicing_status`."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/invoices/{id}/xml",
                path_params={
                    "id": id,
                },
                binary=True,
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
        return BinaryResponse(response)


class InvoicesWithRawResponse:
    """The methods of :class:`Invoices`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Invoices) -> None:
        self._resource = resource
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.finalize = to_raw_response_wrapper(resource.finalize)
        self.mark_paid = to_raw_response_wrapper(resource.mark_paid)
        self.mark_uncollectible = to_raw_response_wrapper(resource.mark_uncollectible)
        self.create_payment_link = to_raw_response_wrapper(resource.create_payment_link)
        self.download_pdf = to_raw_response_wrapper(resource.download_pdf)
        self.refresh = to_raw_response_wrapper(resource.refresh)
        self.void = to_raw_response_wrapper(resource.void)
        self.download_xml = to_raw_response_wrapper(resource.download_xml)

    @property
    def payments(self) -> InvoicesPaymentsWithRawResponse:
        """The payments API."""
        return InvoicesPaymentsWithRawResponse(self._resource.payments)
