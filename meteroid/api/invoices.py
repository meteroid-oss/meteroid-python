# this file is @generated
"""Invoices API."""

from __future__ import annotations

import builtins
import functools
import typing as t
from datetime import datetime

from .. import models as _models
from ..models import (
    EInvoicingStatus,
    EInvoicingStatusLiteral,
    Invoice,
    InvoiceCustomPropertiesRequest,
    InvoiceListResponse,
    InvoiceStatus,
    RecordInvoicePaymentRequest,
    SubscriptionId,
    Transaction,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncInvoicesListPage,
    InvoicesListPage,
)
from ._pagination import (
    AsyncPaginator,
    PagePaging,
    step,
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
    pass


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
        customer_id: str | None = None,
        subscription_id: SubscriptionId | None = None,
        statuses: builtins.list[InvoiceStatus] | None = None,
        einvoicing_status: EInvoicingStatus | EInvoicingStatusLiteral | None = None,
        order_by: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Invoice, AsyncInvoicesListPage]:
        """List invoices with optional filtering by customer, subscription, or status.

        :param customer_id: Filter by customer ID or alias
        :param einvoicing_status: Only invoices whose e-invoice was generated, or failed. Invoices from entities that had not opted in carry no status and match neither.
        :param order_by: Sort order. Format: `column.direction`. Allowed columns: `invoice_number`, `customer_name`, `amount`, `invoice_date`, `status`, `payment_status`. Direction: `asc` or `desc`. Default: `invoice_date.desc`.
        :param page: Page number (0-indexed)
        :param per_page: Number of items per page"""

        async def fetch(page_param: int | None) -> InvoiceListResponse:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v1/invoices",
                    query_params=serialize_query_params(
                        {
                            "customer_id": customer_id,
                            "subscription_id": subscription_id,
                            "statuses": statuses,
                            "einvoicing_status": einvoicing_status,
                            "order_by": order_by,
                            "page": page_param,
                            "per_page": per_page,
                        },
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
            return decode_response(response, InvoiceListResponse)

        paging = PagePaging[InvoiceListResponse, Invoice](
            items=lambda body: body.data,
            total_pages=lambda body: step(
                body.pagination_meta, lambda v: v.total_pages
            ),
            first_page=0,
        )
        return AsyncPaginator(lambda: AsyncInvoicesListPage._first(fetch, page, paging))

    async def retrieve(
        self,
        invoice_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Get invoice

        Retrieve a single invoice with its payment transactions."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v1/invoices/{invoice_id}",
                path_params={
                    "invoice_id": invoice_id,
                },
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
        return decode_response(response, Invoice)

    async def update_custom_properties(
        self,
        invoice_id: str,
        *,
        custom_properties: t.Any,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Update invoice custom properties

        Merge custom property values onto an invoice (send a key with `null` to remove it).
        Values are validated against the tenant's `INVOICE` property definitions. Allowed at any
        status — custom properties are external workflow metadata and stay editable after the invoice
        is finalized."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v1/invoices/{invoice_id}/custom-properties",
                path_params={
                    "invoice_id": invoice_id,
                },
                json_body=to_json_value(
                    InvoiceCustomPropertiesRequest(
                        custom_properties=custom_properties,
                    ),
                    InvoiceCustomPropertiesRequest,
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
        return decode_response(response, Invoice)

    async def download(
        self,
        invoice_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncBinaryResponse:
        """Download invoice PDF

        Download the PDF document for an invoice."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v1/invoices/{invoice_id}/download",
                path_params={
                    "invoice_id": invoice_id,
                },
                binary=True,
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
        return AsyncBinaryResponse(response)

    async def mark_paid(
        self,
        invoice_id: str,
        *,
        amount: int,
        idempotency_key: str,
        paid_at: datetime | None | Unset = UNSET,
        reference: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Transaction:
        """Mark an invoice as paid

        Record an external payment for the entire remaining balance of a finalized invoice. The amount
        must match the remaining balance.

        :param amount: The positive amount received, in minor units of the invoice currency (e.g. cents).
        :param paid_at: When the payment was received, at most a day ahead. Defaults to the current time.
        :param reference: Reference for the external payment, such as a bank transfer ID.
        :param idempotency_key: Required; reuse it only to retry the same request"""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v1/invoices/{invoice_id}/mark-paid",
                path_params={
                    "invoice_id": invoice_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    RecordInvoicePaymentRequest(
                        amount=amount,
                        paid_at=paid_at,
                        reference=reference,
                    ),
                    RecordInvoicePaymentRequest,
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
        return decode_response(response, Transaction)

    async def mark_uncollectible(
        self,
        invoice_id: str,
        *,
        idempotency_key: str,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Mark an invoice as uncollectible

        Transition a finalized invoice to uncollectible and stop its payment reminders.

        :param idempotency_key: Required; reuse it only to retry the same request"""
        await self._request(
            ApiRequest(
                method="post",
                path="/api/v1/invoices/{invoice_id}/mark-uncollectible",
                path_params={
                    "invoice_id": invoice_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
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

    async def refresh(
        self,
        invoice_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Refresh invoice

        Recompute a draft invoice against current usage, credits, coupons and tax, and return it.
        Drafts are also refreshed periodically in the background; use this to force it, e.g. after
        ingesting late events. Rejected while a payment for the invoice is in progress or when the
        invoice was merged into a consolidated parent."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v1/invoices/{invoice_id}/refresh",
                path_params={
                    "invoice_id": invoice_id,
                },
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
        return decode_response(response, Invoice)

    async def download_xml(
        self,
        invoice_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncBinaryResponse:
        """Download invoice e-invoice XML

        Download the structured e-invoice (EN 16931 XML) issued with an invoice. For
        Factur-X the same XML is also embedded in the PDF."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v1/invoices/{invoice_id}/xml",
                path_params={
                    "invoice_id": invoice_id,
                },
                binary=True,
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
        return AsyncBinaryResponse(response)


class AsyncInvoicesWithRawResponse:
    """The methods of :class:`AsyncInvoices`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncInvoices) -> None:
        self._resource = resource
        self.list = async_to_raw_response_wrapper(resource.list)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update_custom_properties = async_to_raw_response_wrapper(
            resource.update_custom_properties
        )
        self.download = async_to_raw_response_wrapper(resource.download)
        self.mark_paid = async_to_raw_response_wrapper(resource.mark_paid)
        self.mark_uncollectible = async_to_raw_response_wrapper(
            resource.mark_uncollectible
        )
        self.refresh = async_to_raw_response_wrapper(resource.refresh)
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
        customer_id: str | None = None,
        subscription_id: SubscriptionId | None = None,
        statuses: builtins.list[InvoiceStatus] | None = None,
        einvoicing_status: EInvoicingStatus | EInvoicingStatusLiteral | None = None,
        order_by: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> InvoicesListPage:
        """List invoices with optional filtering by customer, subscription, or status.

        :param customer_id: Filter by customer ID or alias
        :param einvoicing_status: Only invoices whose e-invoice was generated, or failed. Invoices from entities that had not opted in carry no status and match neither.
        :param order_by: Sort order. Format: `column.direction`. Allowed columns: `invoice_number`, `customer_name`, `amount`, `invoice_date`, `status`, `payment_status`. Direction: `asc` or `desc`. Default: `invoice_date.desc`.
        :param page: Page number (0-indexed)
        :param per_page: Number of items per page"""

        def fetch(page_param: int | None) -> InvoiceListResponse:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v1/invoices",
                    query_params=serialize_query_params(
                        {
                            "customer_id": customer_id,
                            "subscription_id": subscription_id,
                            "statuses": statuses,
                            "einvoicing_status": einvoicing_status,
                            "order_by": order_by,
                            "page": page_param,
                            "per_page": per_page,
                        },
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
            return decode_response(response, InvoiceListResponse)

        paging = PagePaging[InvoiceListResponse, Invoice](
            items=lambda body: body.data,
            total_pages=lambda body: step(
                body.pagination_meta, lambda v: v.total_pages
            ),
            first_page=0,
        )
        return InvoicesListPage._first(fetch, page, paging)

    def retrieve(
        self,
        invoice_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Get invoice

        Retrieve a single invoice with its payment transactions."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v1/invoices/{invoice_id}",
                path_params={
                    "invoice_id": invoice_id,
                },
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
        return decode_response(response, Invoice)

    def update_custom_properties(
        self,
        invoice_id: str,
        *,
        custom_properties: t.Any,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Update invoice custom properties

        Merge custom property values onto an invoice (send a key with `null` to remove it).
        Values are validated against the tenant's `INVOICE` property definitions. Allowed at any
        status — custom properties are external workflow metadata and stay editable after the invoice
        is finalized."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v1/invoices/{invoice_id}/custom-properties",
                path_params={
                    "invoice_id": invoice_id,
                },
                json_body=to_json_value(
                    InvoiceCustomPropertiesRequest(
                        custom_properties=custom_properties,
                    ),
                    InvoiceCustomPropertiesRequest,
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
        return decode_response(response, Invoice)

    def download(
        self,
        invoice_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> BinaryResponse:
        """Download invoice PDF

        Download the PDF document for an invoice."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v1/invoices/{invoice_id}/download",
                path_params={
                    "invoice_id": invoice_id,
                },
                binary=True,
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
        return BinaryResponse(response)

    def mark_paid(
        self,
        invoice_id: str,
        *,
        amount: int,
        idempotency_key: str,
        paid_at: datetime | None | Unset = UNSET,
        reference: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Transaction:
        """Mark an invoice as paid

        Record an external payment for the entire remaining balance of a finalized invoice. The amount
        must match the remaining balance.

        :param amount: The positive amount received, in minor units of the invoice currency (e.g. cents).
        :param paid_at: When the payment was received, at most a day ahead. Defaults to the current time.
        :param reference: Reference for the external payment, such as a bank transfer ID.
        :param idempotency_key: Required; reuse it only to retry the same request"""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v1/invoices/{invoice_id}/mark-paid",
                path_params={
                    "invoice_id": invoice_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    RecordInvoicePaymentRequest(
                        amount=amount,
                        paid_at=paid_at,
                        reference=reference,
                    ),
                    RecordInvoicePaymentRequest,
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
        return decode_response(response, Transaction)

    def mark_uncollectible(
        self,
        invoice_id: str,
        *,
        idempotency_key: str,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Mark an invoice as uncollectible

        Transition a finalized invoice to uncollectible and stop its payment reminders.

        :param idempotency_key: Required; reuse it only to retry the same request"""
        self._request(
            ApiRequest(
                method="post",
                path="/api/v1/invoices/{invoice_id}/mark-uncollectible",
                path_params={
                    "invoice_id": invoice_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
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

    def refresh(
        self,
        invoice_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Invoice:
        """Refresh invoice

        Recompute a draft invoice against current usage, credits, coupons and tax, and return it.
        Drafts are also refreshed periodically in the background; use this to force it, e.g. after
        ingesting late events. Rejected while a payment for the invoice is in progress or when the
        invoice was merged into a consolidated parent."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v1/invoices/{invoice_id}/refresh",
                path_params={
                    "invoice_id": invoice_id,
                },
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
        return decode_response(response, Invoice)

    def download_xml(
        self,
        invoice_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> BinaryResponse:
        """Download invoice e-invoice XML

        Download the structured e-invoice (EN 16931 XML) issued with an invoice. For
        Factur-X the same XML is also embedded in the PDF."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v1/invoices/{invoice_id}/xml",
                path_params={
                    "invoice_id": invoice_id,
                },
                binary=True,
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
        return BinaryResponse(response)


class InvoicesWithRawResponse:
    """The methods of :class:`Invoices`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Invoices) -> None:
        self._resource = resource
        self.list = to_raw_response_wrapper(resource.list)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update_custom_properties = to_raw_response_wrapper(
            resource.update_custom_properties
        )
        self.download = to_raw_response_wrapper(resource.download)
        self.mark_paid = to_raw_response_wrapper(resource.mark_paid)
        self.mark_uncollectible = to_raw_response_wrapper(resource.mark_uncollectible)
        self.refresh = to_raw_response_wrapper(resource.refresh)
        self.download_xml = to_raw_response_wrapper(resource.download_xml)

    @property
    def payments(self) -> InvoicesPaymentsWithRawResponse:
        """The payments API."""
        return InvoicesPaymentsWithRawResponse(self._resource.payments)
