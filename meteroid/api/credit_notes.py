# this file is @generated
"""Credit notes API."""

from __future__ import annotations

import builtins
import typing as t
from datetime import datetime

from .. import models as _models
from ..models import (
    CreditedLine,
    CreditNote,
    CreditNoteList,
    CreditNoteStatus,
    CreditNoteType,
    CreditNoteTypeLiteral,
    IssueCreditNote,
    IssuedStatus,
    IssuedStatusLiteral,
    Order,
    OrderLiteral,
    RefundInput,
    UpdateCreditNote,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncCreditNotesListPage,
    CreditNotesListPage,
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

if t.TYPE_CHECKING:
    from ..models import (
        CreditedLineParam,
        RefundInputParam,
    )


class AsyncCreditNotes(ApiBaseAsync):
    """Credit notes API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCreditNotesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCreditNotesWithRawResponse(self)

    def list(
        self,
        *,
        customer: str | None = None,
        invoice: str | None = None,
        subscription: str | None = None,
        status: builtins.list[CreditNoteStatus] | None = None,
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
    ) -> AsyncPaginator[CreditNote, AsyncCreditNotesListPage]:
        """List credit notes

        The tenant's credit notes, newest first unless `order=asc`, paged by cursor, without their
        lines.

        :param customer: Only this customer's: its id or external id.
        :param invoice: Only those crediting this invoice, by id.
        :param subscription: Only this subscription's, by id or external id.
        :param status: Only those in one of these statuses: repeat the parameter for several (`?status=draft&status=finalized`).
        :param created_after: Only those created after this moment (RFC 3339).
        :param created_before: Only those created before this moment (RFC 3339).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> CreditNoteList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/credit-notes",
                    query_params=serialize_query_params(
                        {
                            "customer": customer,
                            "invoice": invoice,
                            "subscription": subscription,
                            "status": status,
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
            return decode_response(response, CreditNoteList)

        paging = CursorPaging[CreditNoteList, CreditNote](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncCreditNotesListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        invoice: str,
        idempotency_key: str,
        correction: bool | None = None,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        lines: t.Sequence[CreditedLine | CreditedLineParam] | None = None,
        memo: str | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        refund: RefundInput | RefundInputParam | None | Unset = UNSET,
        status: IssuedStatus | IssuedStatusLiteral | None = None,
        type: CreditNoteType | CreditNoteTypeLiteral | str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditNote:
        """Issue a credit note

        Credits a finalized invoice, by line (`lines`, each by its id on the invoice) or in full, as
        the dashboard does: the credit goes back as `type` says (to the customer's
        balance, refunded, or the invoice's debt cancelled), its tax reversed as it was charged.
        Finalized at once unless `status: draft`. A refund note gives its money back as it is issued
        when `refund` says how: through the payment provider, or recorded as refunded outside
        Meteroid; its `refund_status` follows. An `Idempotency-Key` is required: a retry never
        credits twice.

        :param correction: True when it corrects what was billed (days refunded by hand): counted like the notes Meteroid issues for changes, so no later change gives it back again; it reads `origin: correction`. False (by default), a goodwill credit, `origin: manual`, which caps what a later change takes back.
        :param custom_properties: Validated against the tenant's credit note custom property definitions.
        :param invoice: The invoice credited, by id.
        :param lines: The lines credited; none: every line of the invoice in full.
        :param memo: A note printed on it.
        :param reason: Why it is issued.
        :param refund: With `type: refund` and `status: finalized`: the note's `refunded` amount given back as it is issued. Without it, no money moves (`refund_status: not_started`) until it is refunded from the dashboard.
        :param status: `finalized` by default.
        :param type: How the credit goes back: to the customer's balance (by default), refunded, or the invoice's debt cancelled.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/credit-notes",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    IssueCreditNote(
                        correction=correction,
                        custom_properties=custom_properties,
                        invoice=invoice,
                        lines=lines,
                        memo=memo,
                        reason=reason,
                        refund=refund,
                        status=status,
                        type=type,
                    ),
                    IssueCreditNote,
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
        return decode_response(response, CreditNote)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditNote:
        """Get a credit note

        With its lines, rendered as an invoice's."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/credit-notes/{id}",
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
        return decode_response(response, CreditNote)

    async def update(
        self,
        id: str,
        *,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditNote:
        """Update a credit note

        A JSON merge patch of its custom properties.

        :param custom_properties: Merged into the note's: a key sent `null` is removed. Validated against the tenant's credit note custom property definitions."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/credit-notes/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateCreditNote(
                        custom_properties=custom_properties,
                    ),
                    UpdateCreditNote,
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
        return decode_response(response, CreditNote)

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
    ) -> CreditNote:
        """Finalize a draft credit note

        Issues it now: numbered and dated, its credit applied as its `type` says (to the customer's
        balance, refunded, or the invoice's debt cancelled), as the dashboard issues a draft.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/credit-notes/{id}/finalize",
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
        return decode_response(response, CreditNote)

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
        """Download a credit note's PDF

        `404` until it is generated, shortly after the note is finalized: see `files.pdf`."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/credit-notes/{id}/pdf",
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
    ) -> CreditNote:
        """Void a credit note

        Cancels a finalized credit note: the credit it returned to the customer's balance is taken
        back and its invoice owes again what the note credited. A `credit_note.voided` webhook follows.
        Refused for the note of a voided invoice, and for one whose money was refunded or whose
        cancelled debt was carried to a later invoice.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/credit-notes/{id}/void",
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
        return decode_response(response, CreditNote)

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
        """Download a credit note's e-invoice

        The structured e-invoice (EN 16931 XML) issued with it. `404` when it was not issued as one."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/credit-notes/{id}/xml",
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


class AsyncCreditNotesWithRawResponse:
    """The methods of :class:`AsyncCreditNotes`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCreditNotes) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.finalize = async_to_raw_response_wrapper(resource.finalize)
        self.download_pdf = async_to_raw_response_wrapper(resource.download_pdf)
        self.void = async_to_raw_response_wrapper(resource.void)
        self.download_xml = async_to_raw_response_wrapper(resource.download_xml)


class CreditNotes(ApiBaseSync):
    """Credit notes API."""

    @property
    def with_raw_response(self) -> CreditNotesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CreditNotesWithRawResponse(self)

    def list(
        self,
        *,
        customer: str | None = None,
        invoice: str | None = None,
        subscription: str | None = None,
        status: builtins.list[CreditNoteStatus] | None = None,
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
    ) -> CreditNotesListPage:
        """List credit notes

        The tenant's credit notes, newest first unless `order=asc`, paged by cursor, without their
        lines.

        :param customer: Only this customer's: its id or external id.
        :param invoice: Only those crediting this invoice, by id.
        :param subscription: Only this subscription's, by id or external id.
        :param status: Only those in one of these statuses: repeat the parameter for several (`?status=draft&status=finalized`).
        :param created_after: Only those created after this moment (RFC 3339).
        :param created_before: Only those created before this moment (RFC 3339).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> CreditNoteList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/credit-notes",
                    query_params=serialize_query_params(
                        {
                            "customer": customer,
                            "invoice": invoice,
                            "subscription": subscription,
                            "status": status,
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
            return decode_response(response, CreditNoteList)

        paging = CursorPaging[CreditNoteList, CreditNote](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return CreditNotesListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        invoice: str,
        idempotency_key: str,
        correction: bool | None = None,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        lines: t.Sequence[CreditedLine | CreditedLineParam] | None = None,
        memo: str | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        refund: RefundInput | RefundInputParam | None | Unset = UNSET,
        status: IssuedStatus | IssuedStatusLiteral | None = None,
        type: CreditNoteType | CreditNoteTypeLiteral | str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditNote:
        """Issue a credit note

        Credits a finalized invoice, by line (`lines`, each by its id on the invoice) or in full, as
        the dashboard does: the credit goes back as `type` says (to the customer's
        balance, refunded, or the invoice's debt cancelled), its tax reversed as it was charged.
        Finalized at once unless `status: draft`. A refund note gives its money back as it is issued
        when `refund` says how: through the payment provider, or recorded as refunded outside
        Meteroid; its `refund_status` follows. An `Idempotency-Key` is required: a retry never
        credits twice.

        :param correction: True when it corrects what was billed (days refunded by hand): counted like the notes Meteroid issues for changes, so no later change gives it back again; it reads `origin: correction`. False (by default), a goodwill credit, `origin: manual`, which caps what a later change takes back.
        :param custom_properties: Validated against the tenant's credit note custom property definitions.
        :param invoice: The invoice credited, by id.
        :param lines: The lines credited; none: every line of the invoice in full.
        :param memo: A note printed on it.
        :param reason: Why it is issued.
        :param refund: With `type: refund` and `status: finalized`: the note's `refunded` amount given back as it is issued. Without it, no money moves (`refund_status: not_started`) until it is refunded from the dashboard.
        :param status: `finalized` by default.
        :param type: How the credit goes back: to the customer's balance (by default), refunded, or the invoice's debt cancelled.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/credit-notes",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    IssueCreditNote(
                        correction=correction,
                        custom_properties=custom_properties,
                        invoice=invoice,
                        lines=lines,
                        memo=memo,
                        reason=reason,
                        refund=refund,
                        status=status,
                        type=type,
                    ),
                    IssueCreditNote,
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
        return decode_response(response, CreditNote)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditNote:
        """Get a credit note

        With its lines, rendered as an invoice's."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/credit-notes/{id}",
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
        return decode_response(response, CreditNote)

    def update(
        self,
        id: str,
        *,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreditNote:
        """Update a credit note

        A JSON merge patch of its custom properties.

        :param custom_properties: Merged into the note's: a key sent `null` is removed. Validated against the tenant's credit note custom property definitions."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/credit-notes/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateCreditNote(
                        custom_properties=custom_properties,
                    ),
                    UpdateCreditNote,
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
        return decode_response(response, CreditNote)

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
    ) -> CreditNote:
        """Finalize a draft credit note

        Issues it now: numbered and dated, its credit applied as its `type` says (to the customer's
        balance, refunded, or the invoice's debt cancelled), as the dashboard issues a draft.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/credit-notes/{id}/finalize",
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
        return decode_response(response, CreditNote)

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
        """Download a credit note's PDF

        `404` until it is generated, shortly after the note is finalized: see `files.pdf`."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/credit-notes/{id}/pdf",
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
    ) -> CreditNote:
        """Void a credit note

        Cancels a finalized credit note: the credit it returned to the customer's balance is taken
        back and its invoice owes again what the note credited. A `credit_note.voided` webhook follows.
        Refused for the note of a voided invoice, and for one whose money was refunded or whose
        cancelled debt was carried to a later invoice.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/credit-notes/{id}/void",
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
        return decode_response(response, CreditNote)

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
        """Download a credit note's e-invoice

        The structured e-invoice (EN 16931 XML) issued with it. `404` when it was not issued as one."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/credit-notes/{id}/xml",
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


class CreditNotesWithRawResponse:
    """The methods of :class:`CreditNotes`, returning an :class:`APIResponse`."""

    def __init__(self, resource: CreditNotes) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.finalize = to_raw_response_wrapper(resource.finalize)
        self.download_pdf = to_raw_response_wrapper(resource.download_pdf)
        self.void = to_raw_response_wrapper(resource.void)
        self.download_xml = to_raw_response_wrapper(resource.download_xml)
