# this file is @generated
"""Customers API."""

from __future__ import annotations

import functools
import typing as t
from datetime import datetime

from .. import models as _models
from ..models import (
    Acquisition,
    Address,
    CreateCustomer,
    CreatePortalToken,
    Customer,
    CustomerInvoicingInput,
    CustomerKind,
    CustomerKindLiteral,
    CustomerList,
    CustomerTaxInput,
    Order,
    OrderLiteral,
    PaymentMethodOptionList,
    PaymentMethodSetup,
    PaymentMethodSetupInput,
    PaymentMethodSetupType,
    PaymentMethodSetupTypeLiteral,
    PortalScope,
    PortalScopeLiteral,
    PortalToken,
    ResourceName,
    ShippingAddress,
    SignupInput,
    UpdateCustomer,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncCustomersListPage,
    CustomersListPage,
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
from .customers_payment_methods import (
    AsyncCustomersPaymentMethods,
    AsyncCustomersPaymentMethodsWithRawResponse,
    CustomersPaymentMethods,
    CustomersPaymentMethodsWithRawResponse,
)

if t.TYPE_CHECKING:
    from ..models import (
        AcquisitionParam,
        AddressParam,
        CustomerInvoicingInputParam,
        CustomerTaxInputParam,
        ResourceNameParam,
        ShippingAddressParam,
        SignupInputParam,
    )


class AsyncCustomers(ApiBaseAsync):
    """Customers API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCustomersWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCustomersWithRawResponse(self)

    @functools.cached_property
    def payment_methods(self) -> AsyncCustomersPaymentMethods:
        """The payment methods API."""
        return AsyncCustomersPaymentMethods(self._cfg, self._httpx_client)

    def list(
        self,
        *,
        search: str | None = None,
        include_archived: bool | None = None,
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
    ) -> AsyncPaginator[Customer, AsyncCustomersListPage]:
        """List customers

        The tenant's live customers, newest first unless `order=asc`, paged by cursor; the archived
        ones too with `include_archived=true`.

        :param search: Matched anywhere in the name, the external id or the email, ignoring case.
        :param include_archived: The archived customers too; `false` by default.
        :param updated_after: Only those changed after this moment (RFC 3339), to sync changes since a last read. A change can commit under a time earlier than one already read: ask from the latest `updated_at` read minus 5 minutes, and skip what reads again unchanged.
        :param created_after: Only those created after this moment (RFC 3339).
        :param created_before: Only those created before this moment (RFC 3339).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> CustomerList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers",
                    query_params=serialize_query_params(
                        {
                            "search": search,
                            "include_archived": include_archived,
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
            return decode_response(response, CustomerList)

        paging = CursorPaging[CustomerList, Customer](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncCustomersListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        acquisition: Acquisition | AcquisitionParam | None | Unset = UNSET,
        billing_address: Address | AddressParam | None | Unset = UNSET,
        currency: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        email: str | None | Unset = UNSET,
        external_id: str | None | Unset = UNSET,
        first_name: str | None | Unset = UNSET,
        invoicing: CustomerInvoicingInput | CustomerInvoicingInputParam | None = None,
        last_name: str | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        phone: str | None | Unset = UNSET,
        shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET,
        signup: SignupInput | SignupInputParam | None | Unset = UNSET,
        tax: CustomerTaxInput | CustomerTaxInputParam | None = None,
        type: CustomerKind | CustomerKindLiteral | str | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Create a customer

        Answers the customer created. A company needs a `name`; an individual a `first_name`, a
        `last_name` and a billing country, its `name` made of them. `currency` is one of the
        tenant's, else set by the customer's first subscription, invoice or wallet credit, and fixed
        once it has one of them; the invoicing entity is the tenant's default unless `invoicing.entity` names
        another. An `external_id` another customer has is refused (`409 code_taken` at `/external_id`).
        With `signup`, the customer is subscribed to a product family's sign-up plan in the same
        transaction: a plan that cannot sign it up refuses the customer too (`422` under `/signup`).

        :param acquisition: Where the customer came from.
        :param billing_address: The address printed on its invoices; an individual needs one with a `country`.
        :param currency: One of the tenant's currencies (ISO 4217), read in upper case. Omitted: the customer's first subscription, invoice or wallet credit sets it.
        :param custom_properties: Values of the tenant's customer properties, by key, checked against their definitions (`GET /custom-property-definitions`).
        :param email: The billing email.
        :param external_id: The integrator's own id, unique per tenant (`409 code_taken` when another customer has it), which paths then take. 1 to 255 bytes, never starting like a customer id (`cus_`).
        :param first_name: The person's given name; required, with `last_name`, for an individual.
        :param invoicing: How its invoices are issued and sent; the tenant's default invoicing entity when left out.
        :param last_name: The person's family name; required, with `first_name`, for an individual.
        :param name: Required for a company, 1 to 255 characters; a person's is made of `first_name` and `last_name`.
        :param phone: The customer's phone number, kept as written.
        :param shipping_address: Where goods are shipped.
        :param signup: On creation only: subscribes the customer to a product family's sign-up plan, both written or neither, where sign-up plans are available. A restricted key needs the subscriptions write permission as well.
        :param tax: How the customer is taxed; taxable, with no identifier, when left out.
        :param type: A company or a person; `company` by default.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateCustomer(
                        acquisition=acquisition,
                        billing_address=billing_address,
                        currency=currency,
                        custom_properties=custom_properties,
                        email=email,
                        external_id=external_id,
                        first_name=first_name,
                        invoicing=invoicing,
                        last_name=last_name,
                        name=name,
                        phone=phone,
                        shipping_address=shipping_address,
                        signup=signup,
                        tax=tax,
                        type=type,
                    ),
                    CreateCustomer,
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
        return decode_response(response, Customer)

    async def retrieve(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Get a customer

        By id or external id; an archived one too."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}",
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
        return decode_response(response, Customer)

    async def update(
        self,
        id_or_external_id: str,
        *,
        acquisition: Acquisition | AcquisitionParam | None | Unset = UNSET,
        billing_address: Address | AddressParam | None | Unset = UNSET,
        currency: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        email: str | None | Unset = UNSET,
        external_id: str | None | Unset = UNSET,
        first_name: str | None | Unset = UNSET,
        invoicing: CustomerInvoicingInput
        | CustomerInvoicingInputParam
        | None
        | Unset = UNSET,
        last_name: str | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        phone: str | None | Unset = UNSET,
        shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET,
        tax: CustomerTaxInput | CustomerTaxInputParam | None | Unset = UNSET,
        type: CustomerKind | CustomerKindLiteral | str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Update a customer

        A JSON merge patch of the customer as written (`POST /customers`): a field left out is
        unchanged, `null` clears it, an object (an address, `tax`, `invoicing`,
        `custom_properties`) is merged field by field and a list is replaced.

        :param acquisition: Recorded as on create: a first touch already recorded is kept.
        :param billing_address: Merged part by part; `null` removes the address.
        :param currency: One of the tenant's currencies (ISO 4217). Replaced only while the customer has no live subscription, finalized invoice or credits in it; never removed.
        :param custom_properties: Merged by key: `null` removes a property.
        :param email: The billing email.
        :param external_id: The integrator's own id, unique per tenant; `null` removes it.
        :param first_name: The person's given name.
        :param invoicing: Merged field by field; `emails` and `preferred_locales` are replaced.
        :param last_name: The person's family name.
        :param name: A company's name, 1 to 255 characters.
        :param phone: The customer's phone number.
        :param shipping_address: Merged field by field; `null` removes it.
        :param tax: Merged field by field; `custom_rates` is replaced.
        :param type: A company or a person."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/customers/{id_or_external_id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    UpdateCustomer(
                        acquisition=acquisition,
                        billing_address=billing_address,
                        currency=currency,
                        custom_properties=custom_properties,
                        email=email,
                        external_id=external_id,
                        first_name=first_name,
                        invoicing=invoicing,
                        last_name=last_name,
                        name=name,
                        phone=phone,
                        shipping_address=shipping_address,
                        tax=tax,
                        type=type,
                    ),
                    UpdateCustomer,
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
        return decode_response(response, Customer)

    async def archive(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Archive a customer

        Nothing linked to it is deleted. A customer with a subscription that is active, in trial or
        waiting for its activation is refused: cancel them first.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/archive",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, Customer)

    async def list_payment_method_options(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PaymentMethodOptionList:
        """List a customer's payment method options

        The payment methods the customer may set up with `POST …/payment-method-setups`, per the
        providers of their invoicing entity."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/payment-method-options",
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
        return decode_response(response, PaymentMethodOptionList)

    async def create_payment_method_setup(
        self,
        id_or_external_id: str,
        *,
        return_url: str,
        type: PaymentMethodSetupType | PaymentMethodSetupTypeLiteral | str,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PaymentMethodSetup:
        """Start a payment method set-up

        The page to send the customer's browser to, to add a card or a direct debit mandate from your
        own UI. They come back to `return_url`.

        :param return_url: Your page the customer comes back to, with `meteroid_status=succeeded|processing|failed|canceled`. A hint for your UI: confirm with the payment methods' list or a webhook.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/payment-method-setups",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    PaymentMethodSetupInput(
                        return_url=return_url,
                        type=type,
                    ),
                    PaymentMethodSetupInput,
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
        return decode_response(response, PaymentMethodSetup)

    async def create_portal_token(
        self,
        id_or_external_id: str,
        *,
        attributes: dict[str, str] | None = None,
        expires_in: int | None | Unset = UNSET,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        return_url: str | None | Unset = UNSET,
        scopes: t.Sequence[PortalScope | PortalScopeLiteral] | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PortalToken:
        """Issue a portal token

        A token opening the customer portal, or reading the customer's billing state from a browser
        with the read scope. The body may be left out: a day, every scope.

        :param attributes: The attributes it may assert, `{"site.environment": "staging"}`.
        :param expires_in: Lifetime in seconds, 60 to 2592000 (30 days); a day by default.
        :param resource: The one resource a browser holding the token may check and read the entitlements of (`{"id": …}` or `{"type": …, "key": …}`); without it, the customer only.
        :param return_url: Your page to send the customer back to after a payment provider's own page (adding a card or a mandate, paying an invoice), with `meteroid_status=succeeded|processing|failed|canceled`. A hint for your UI: confirm through the API or a webhook. Without it, the customer stays on the portal. An embedded portal ignores it: its tab closes and the embed reports the outcome.
        :param scopes: Every scope by default; `["read"]` for a token that only reads, e.g. to gate features in a browser.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/portal-token",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreatePortalToken(
                        attributes=attributes,
                        expires_in=expires_in,
                        resource=resource,
                        return_url=return_url,
                        scopes=scopes,
                    ),
                    CreatePortalToken,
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
        return decode_response(response, PortalToken)

    async def unarchive(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Restore an archived customer

        Brings the customer back into lists and new uses, and answers it. Restoring a live customer
        changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/unarchive",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, Customer)


class AsyncCustomersWithRawResponse:
    """The methods of :class:`AsyncCustomers`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCustomers) -> None:
        self._resource = resource
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.list_payment_method_options = async_to_raw_response_wrapper(
            resource.list_payment_method_options
        )
        self.create_payment_method_setup = async_to_raw_response_wrapper(
            resource.create_payment_method_setup
        )
        self.create_portal_token = async_to_raw_response_wrapper(
            resource.create_portal_token
        )
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)

    @property
    def payment_methods(self) -> AsyncCustomersPaymentMethodsWithRawResponse:
        """The payment methods API."""
        return AsyncCustomersPaymentMethodsWithRawResponse(
            self._resource.payment_methods
        )


class Customers(ApiBaseSync):
    """Customers API."""

    @property
    def with_raw_response(self) -> CustomersWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CustomersWithRawResponse(self)

    @functools.cached_property
    def payment_methods(self) -> CustomersPaymentMethods:
        """The payment methods API."""
        return CustomersPaymentMethods(self._cfg, self._httpx_client)

    def list(
        self,
        *,
        search: str | None = None,
        include_archived: bool | None = None,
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
    ) -> CustomersListPage:
        """List customers

        The tenant's live customers, newest first unless `order=asc`, paged by cursor; the archived
        ones too with `include_archived=true`.

        :param search: Matched anywhere in the name, the external id or the email, ignoring case.
        :param include_archived: The archived customers too; `false` by default.
        :param updated_after: Only those changed after this moment (RFC 3339), to sync changes since a last read. A change can commit under a time earlier than one already read: ask from the latest `updated_at` read minus 5 minutes, and skip what reads again unchanged.
        :param created_after: Only those created after this moment (RFC 3339).
        :param created_before: Only those created before this moment (RFC 3339).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> CustomerList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/customers",
                    query_params=serialize_query_params(
                        {
                            "search": search,
                            "include_archived": include_archived,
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
            return decode_response(response, CustomerList)

        paging = CursorPaging[CustomerList, Customer](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return CustomersListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        acquisition: Acquisition | AcquisitionParam | None | Unset = UNSET,
        billing_address: Address | AddressParam | None | Unset = UNSET,
        currency: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        email: str | None | Unset = UNSET,
        external_id: str | None | Unset = UNSET,
        first_name: str | None | Unset = UNSET,
        invoicing: CustomerInvoicingInput | CustomerInvoicingInputParam | None = None,
        last_name: str | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        phone: str | None | Unset = UNSET,
        shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET,
        signup: SignupInput | SignupInputParam | None | Unset = UNSET,
        tax: CustomerTaxInput | CustomerTaxInputParam | None = None,
        type: CustomerKind | CustomerKindLiteral | str | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Create a customer

        Answers the customer created. A company needs a `name`; an individual a `first_name`, a
        `last_name` and a billing country, its `name` made of them. `currency` is one of the
        tenant's, else set by the customer's first subscription, invoice or wallet credit, and fixed
        once it has one of them; the invoicing entity is the tenant's default unless `invoicing.entity` names
        another. An `external_id` another customer has is refused (`409 code_taken` at `/external_id`).
        With `signup`, the customer is subscribed to a product family's sign-up plan in the same
        transaction: a plan that cannot sign it up refuses the customer too (`422` under `/signup`).

        :param acquisition: Where the customer came from.
        :param billing_address: The address printed on its invoices; an individual needs one with a `country`.
        :param currency: One of the tenant's currencies (ISO 4217), read in upper case. Omitted: the customer's first subscription, invoice or wallet credit sets it.
        :param custom_properties: Values of the tenant's customer properties, by key, checked against their definitions (`GET /custom-property-definitions`).
        :param email: The billing email.
        :param external_id: The integrator's own id, unique per tenant (`409 code_taken` when another customer has it), which paths then take. 1 to 255 bytes, never starting like a customer id (`cus_`).
        :param first_name: The person's given name; required, with `last_name`, for an individual.
        :param invoicing: How its invoices are issued and sent; the tenant's default invoicing entity when left out.
        :param last_name: The person's family name; required, with `first_name`, for an individual.
        :param name: Required for a company, 1 to 255 characters; a person's is made of `first_name` and `last_name`.
        :param phone: The customer's phone number, kept as written.
        :param shipping_address: Where goods are shipped.
        :param signup: On creation only: subscribes the customer to a product family's sign-up plan, both written or neither, where sign-up plans are available. A restricted key needs the subscriptions write permission as well.
        :param tax: How the customer is taxed; taxable, with no identifier, when left out.
        :param type: A company or a person; `company` by default.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateCustomer(
                        acquisition=acquisition,
                        billing_address=billing_address,
                        currency=currency,
                        custom_properties=custom_properties,
                        email=email,
                        external_id=external_id,
                        first_name=first_name,
                        invoicing=invoicing,
                        last_name=last_name,
                        name=name,
                        phone=phone,
                        shipping_address=shipping_address,
                        signup=signup,
                        tax=tax,
                        type=type,
                    ),
                    CreateCustomer,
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
        return decode_response(response, Customer)

    def retrieve(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Get a customer

        By id or external id; an archived one too."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}",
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
        return decode_response(response, Customer)

    def update(
        self,
        id_or_external_id: str,
        *,
        acquisition: Acquisition | AcquisitionParam | None | Unset = UNSET,
        billing_address: Address | AddressParam | None | Unset = UNSET,
        currency: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        email: str | None | Unset = UNSET,
        external_id: str | None | Unset = UNSET,
        first_name: str | None | Unset = UNSET,
        invoicing: CustomerInvoicingInput
        | CustomerInvoicingInputParam
        | None
        | Unset = UNSET,
        last_name: str | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        phone: str | None | Unset = UNSET,
        shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET,
        tax: CustomerTaxInput | CustomerTaxInputParam | None | Unset = UNSET,
        type: CustomerKind | CustomerKindLiteral | str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Update a customer

        A JSON merge patch of the customer as written (`POST /customers`): a field left out is
        unchanged, `null` clears it, an object (an address, `tax`, `invoicing`,
        `custom_properties`) is merged field by field and a list is replaced.

        :param acquisition: Recorded as on create: a first touch already recorded is kept.
        :param billing_address: Merged part by part; `null` removes the address.
        :param currency: One of the tenant's currencies (ISO 4217). Replaced only while the customer has no live subscription, finalized invoice or credits in it; never removed.
        :param custom_properties: Merged by key: `null` removes a property.
        :param email: The billing email.
        :param external_id: The integrator's own id, unique per tenant; `null` removes it.
        :param first_name: The person's given name.
        :param invoicing: Merged field by field; `emails` and `preferred_locales` are replaced.
        :param last_name: The person's family name.
        :param name: A company's name, 1 to 255 characters.
        :param phone: The customer's phone number.
        :param shipping_address: Merged field by field; `null` removes it.
        :param tax: Merged field by field; `custom_rates` is replaced.
        :param type: A company or a person."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/customers/{id_or_external_id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    UpdateCustomer(
                        acquisition=acquisition,
                        billing_address=billing_address,
                        currency=currency,
                        custom_properties=custom_properties,
                        email=email,
                        external_id=external_id,
                        first_name=first_name,
                        invoicing=invoicing,
                        last_name=last_name,
                        name=name,
                        phone=phone,
                        shipping_address=shipping_address,
                        tax=tax,
                        type=type,
                    ),
                    UpdateCustomer,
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
        return decode_response(response, Customer)

    def archive(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Archive a customer

        Nothing linked to it is deleted. A customer with a subscription that is active, in trial or
        waiting for its activation is refused: cancel them first.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/archive",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, Customer)

    def list_payment_method_options(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PaymentMethodOptionList:
        """List a customer's payment method options

        The payment methods the customer may set up with `POST …/payment-method-setups`, per the
        providers of their invoicing entity."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/customers/{id_or_external_id}/payment-method-options",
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
        return decode_response(response, PaymentMethodOptionList)

    def create_payment_method_setup(
        self,
        id_or_external_id: str,
        *,
        return_url: str,
        type: PaymentMethodSetupType | PaymentMethodSetupTypeLiteral | str,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PaymentMethodSetup:
        """Start a payment method set-up

        The page to send the customer's browser to, to add a card or a direct debit mandate from your
        own UI. They come back to `return_url`.

        :param return_url: Your page the customer comes back to, with `meteroid_status=succeeded|processing|failed|canceled`. A hint for your UI: confirm with the payment methods' list or a webhook.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/payment-method-setups",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    PaymentMethodSetupInput(
                        return_url=return_url,
                        type=type,
                    ),
                    PaymentMethodSetupInput,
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
        return decode_response(response, PaymentMethodSetup)

    def create_portal_token(
        self,
        id_or_external_id: str,
        *,
        attributes: dict[str, str] | None = None,
        expires_in: int | None | Unset = UNSET,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        return_url: str | None | Unset = UNSET,
        scopes: t.Sequence[PortalScope | PortalScopeLiteral] | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> PortalToken:
        """Issue a portal token

        A token opening the customer portal, or reading the customer's billing state from a browser
        with the read scope. The body may be left out: a day, every scope.

        :param attributes: The attributes it may assert, `{"site.environment": "staging"}`.
        :param expires_in: Lifetime in seconds, 60 to 2592000 (30 days); a day by default.
        :param resource: The one resource a browser holding the token may check and read the entitlements of (`{"id": …}` or `{"type": …, "key": …}`); without it, the customer only.
        :param return_url: Your page to send the customer back to after a payment provider's own page (adding a card or a mandate, paying an invoice), with `meteroid_status=succeeded|processing|failed|canceled`. A hint for your UI: confirm through the API or a webhook. Without it, the customer stays on the portal. An embedded portal ignores it: its tab closes and the embed reports the outcome.
        :param scopes: Every scope by default; `["read"]` for a token that only reads, e.g. to gate features in a browser.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/portal-token",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreatePortalToken(
                        attributes=attributes,
                        expires_in=expires_in,
                        resource=resource,
                        return_url=return_url,
                        scopes=scopes,
                    ),
                    CreatePortalToken,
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
        return decode_response(response, PortalToken)

    def unarchive(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Restore an archived customer

        Brings the customer back into lists and new uses, and answers it. Restoring a live customer
        changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/customers/{id_or_external_id}/unarchive",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, Customer)


class CustomersWithRawResponse:
    """The methods of :class:`Customers`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Customers) -> None:
        self._resource = resource
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.list_payment_method_options = to_raw_response_wrapper(
            resource.list_payment_method_options
        )
        self.create_payment_method_setup = to_raw_response_wrapper(
            resource.create_payment_method_setup
        )
        self.create_portal_token = to_raw_response_wrapper(resource.create_portal_token)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)

    @property
    def payment_methods(self) -> CustomersPaymentMethodsWithRawResponse:
        """The payment methods API."""
        return CustomersPaymentMethodsWithRawResponse(self._resource.payment_methods)
