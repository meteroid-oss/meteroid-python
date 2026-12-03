# this file is @generated
"""Customers API."""

from __future__ import annotations

import builtins
import typing as t

from .. import models as _models
from ..models import (
    Address,
    Currency,
    CurrencyLiteral,
    Customer,
    CustomerCreateRequest,
    CustomerListResponse,
    CustomerPatchRequest,
    CustomerPortalScope,
    CustomerPortalScopeLiteral,
    CustomerPortalTokenRequest,
    CustomerPortalTokenResponse,
    CustomerType,
    CustomerTypeLiteral,
    CustomerUpdateRequest,
    CustomTaxRate,
    ElectronicAddress,
    EntitlementSnapshot,
    InvoicingEntityId,
    ShippingAddress,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncCustomersListPage,
    CustomersListPage,
)
from ._pagination import (
    AsyncPaginator,
    PagePaging,
    step,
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
        AddressParam,
        CustomTaxRateParam,
        ElectronicAddressParam,
        ShippingAddressParam,
    )


class AsyncCustomers(ApiBaseAsync):
    """Customers API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCustomersWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCustomersWithRawResponse(self)

    def list(
        self,
        *,
        order_by: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        search: str | None = None,
        archived: bool | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Customer, AsyncCustomersListPage]:
        """List customers with optional pagination and search filtering.

        :param order_by: Sort order. Format: `column.direction`. Allowed columns: `name`, `email`, `alias`, `created_at`. Direction: `asc` or `desc`. Default: `created_at.desc`.
        :param page: Page number (0-indexed)
        :param per_page: Number of items per page
        :param archived: Flattened into the list's query, a value reads as text: parsed from it."""

        async def fetch(page_param: int | None) -> CustomerListResponse:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v1/customers",
                    query_params=serialize_query_params(
                        {
                            "order_by": order_by,
                            "page": page_param,
                            "per_page": per_page,
                            "search": search,
                            "archived": archived,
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
            return decode_response(response, CustomerListResponse)

        paging = PagePaging[CustomerListResponse, Customer](
            items=lambda body: body.data,
            total_pages=lambda body: step(
                body.pagination_meta, lambda v: v.total_pages
            ),
            first_page=0,
        )
        return AsyncPaginator(
            lambda: AsyncCustomersListPage._first(fetch, page, paging)
        )

    async def create(
        self,
        *,
        alias: str | None | Unset = UNSET,
        billing_address: Address | AddressParam | None | Unset = UNSET,
        billing_email: str | None | Unset = UNSET,
        buyer_reference: str | None | Unset = UNSET,
        connected_account_id: str | None | Unset = UNSET,
        currency: Currency | CurrencyLiteral | None | Unset = UNSET,
        custom_properties: t.Any = None,
        custom_taxes: t.Sequence[CustomTaxRate | CustomTaxRateParam] | None = None,
        customer_type: CustomerType | CustomerTypeLiteral | None = None,
        electronic_address: ElectronicAddress
        | ElectronicAddressParam
        | None
        | Unset = UNSET,
        exemption_reason: str | None | Unset = UNSET,
        first_name: str | None | Unset = UNSET,
        invoicing_emails: builtins.list[str] | None = None,
        invoicing_entity_id: InvoicingEntityId | None | Unset = UNSET,
        invoicing_language: str | None | Unset = UNSET,
        is_tax_exempt: bool | None | Unset = UNSET,
        last_name: str | None | Unset = UNSET,
        legal_number: str | None | Unset = UNSET,
        name: str | None = None,
        phone: str | None | Unset = UNSET,
        preferred_locales: builtins.list[str] | None | Unset = UNSET,
        shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET,
        signup_product_family_id: str | None | Unset = UNSET,
        subscribe_to_signup_plan: bool | None = None,
        vat_number: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Create customer

        :param buyer_reference: BT-10 — the reference the buyer routes invoices by (a Leitweg-ID for German public bodies). Required by XRechnung.
        :param currency: One of the tenant's currencies. Omitted: the first subscription, invoice or wallet credit sets it.
        :param custom_properties: User-defined custom property values, keyed by definition `key`. Validated against the tenant's `CUSTOMER` property definitions. Omit to leave unset.
        :param customer_type: `INDIVIDUAL` requires `first_name`, `last_name`, and a billing-address country.
        :param electronic_address: BT-49 — where the buyer receives e-invoices.
        :param exemption_reason: Free-text legal exemption mention surfaced on exempt invoices.
        :param invoicing_language: Deprecated: use `preferred_locales`. Applied only when `preferred_locales` is absent.
        :param legal_number: BT-47 — the buyer's national register identifier (SIREN/SIRET, HRB).
        :param name: Required for `COMPANY`. Ignored for `INDIVIDUAL`: derived from `first_name` + `last_name`.
        :param preferred_locales: Preferred document languages, most-preferred first (BCP-47 tags, e.g. `["fr-FR", "en"]`); overrides the invoicing entity default. The first one the renderer has a template for wins, so an unsupported entry alongside a supported one just falls through; a list of only unsupported ones is rejected.
        :param subscribe_to_signup_plan: Subscribes the customer to the sign-up plan of `signup_product_family_id`, or of the only product line that has one. Needs the customer portal's self-service."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v1/customers",
                json_body=to_json_value(
                    CustomerCreateRequest(
                        alias=alias,
                        billing_address=billing_address,
                        billing_email=billing_email,
                        buyer_reference=buyer_reference,
                        connected_account_id=connected_account_id,
                        currency=currency,
                        custom_properties=custom_properties,
                        custom_taxes=custom_taxes,
                        customer_type=customer_type,
                        electronic_address=electronic_address,
                        exemption_reason=exemption_reason,
                        first_name=first_name,
                        invoicing_emails=invoicing_emails,
                        invoicing_entity_id=invoicing_entity_id,
                        invoicing_language=invoicing_language,
                        is_tax_exempt=is_tax_exempt,
                        last_name=last_name,
                        legal_number=legal_number,
                        name=name,
                        phone=phone,
                        preferred_locales=preferred_locales,
                        shipping_address=shipping_address,
                        signup_product_family_id=signup_product_family_id,
                        subscribe_to_signup_plan=subscribe_to_signup_plan,
                        vat_number=vat_number,
                    ),
                    CustomerCreateRequest,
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
        return decode_response(response, Customer)

    async def retrieve(
        self,
        id_or_alias: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Get customer

        Retrieve a single customer by ID or alias."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v1/customers/{id_or_alias}",
                path_params={
                    "id_or_alias": id_or_alias,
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
        return decode_response(response, Customer)

    async def replace(
        self,
        id_or_alias: str,
        *,
        custom_taxes: t.Sequence[CustomTaxRate | CustomTaxRateParam],
        invoicing_emails: builtins.list[str],
        invoicing_entity_id: InvoicingEntityId,
        alias: str | None | Unset = UNSET,
        billing_address: Address | AddressParam | None | Unset = UNSET,
        billing_email: str | None | Unset = UNSET,
        buyer_reference: str | None | Unset = UNSET,
        currency: Currency | CurrencyLiteral | None | Unset = UNSET,
        custom_properties: t.Any = None,
        customer_type: CustomerType | CustomerTypeLiteral | None | Unset = UNSET,
        electronic_address: ElectronicAddress
        | ElectronicAddressParam
        | None
        | Unset = UNSET,
        exemption_reason: str | None | Unset = UNSET,
        first_name: str | None | Unset = UNSET,
        invoicing_language: str | None | Unset = UNSET,
        is_tax_exempt: bool | None | Unset = UNSET,
        last_name: str | None | Unset = UNSET,
        legal_number: str | None | Unset = UNSET,
        name: str | None = None,
        phone: str | None | Unset = UNSET,
        preferred_locales: builtins.list[str] | None | Unset = UNSET,
        shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET,
        vat_number: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Update customer

        :param buyer_reference: BT-10 — the reference the buyer routes invoices by (a Leitweg-ID for German public bodies). Required by XRechnung.
        :param currency: Omit to keep the stored value. Fixed once the customer has a live subscription, a finalized invoice or credits in it; never removed.
        :param custom_properties: User-defined custom property values (full replace). Omit to leave unchanged.
        :param customer_type: `INDIVIDUAL` requires `first_name`, `last_name`, and a billing-address country. Omit to keep the stored type — a full replace never silently reclassifies a customer.
        :param electronic_address: BT-49 — where the buyer receives e-invoices. A full replace: omit it to clear it.
        :param exemption_reason: Free-text legal exemption mention surfaced on exempt invoices.
        :param first_name: Omit to keep the stored value (a full replace does not blank a person's name).
        :param invoicing_language: Deprecated: use `preferred_locales`. Applied only when `preferred_locales` is absent.
        :param legal_number: BT-47 — the buyer's national register identifier (SIREN/SIRET, HRB).
        :param name: Required for `COMPANY`. Ignored for `INDIVIDUAL`: derived from `first_name` + `last_name`.
        :param preferred_locales: Preferred document languages, most-preferred first (BCP-47 tags, e.g. `["fr-FR", "en"]`); overrides the invoicing entity default. Omit or send `[]` to reset to that default (full-replace update)."""
        response = await self._request(
            ApiRequest(
                method="put",
                path="/api/v1/customers/{id_or_alias}",
                path_params={
                    "id_or_alias": id_or_alias,
                },
                json_body=to_json_value(
                    CustomerUpdateRequest(
                        alias=alias,
                        billing_address=billing_address,
                        billing_email=billing_email,
                        buyer_reference=buyer_reference,
                        currency=currency,
                        custom_properties=custom_properties,
                        custom_taxes=custom_taxes,
                        customer_type=customer_type,
                        electronic_address=electronic_address,
                        exemption_reason=exemption_reason,
                        first_name=first_name,
                        invoicing_emails=invoicing_emails,
                        invoicing_entity_id=invoicing_entity_id,
                        invoicing_language=invoicing_language,
                        is_tax_exempt=is_tax_exempt,
                        last_name=last_name,
                        legal_number=legal_number,
                        name=name,
                        phone=phone,
                        preferred_locales=preferred_locales,
                        shipping_address=shipping_address,
                        vat_number=vat_number,
                    ),
                    CustomerUpdateRequest,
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
        return decode_response(response, Customer)

    async def archive(
        self,
        id_or_alias: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Archive a customer

        No linked entity will be deleted. You need to terminate all active subscriptions before archiving a customer, or the call will fail."""
        await self._request(
            ApiRequest(
                method="delete",
                path="/api/v1/customers/{id_or_alias}",
                path_params={
                    "id_or_alias": id_or_alias,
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

    async def update(
        self,
        id_or_alias: str,
        *,
        alias: str | None | Unset = UNSET,
        billing_address: Address | AddressParam | None | Unset = UNSET,
        billing_email: str | None | Unset = UNSET,
        buyer_reference: str | None | Unset = UNSET,
        currency: Currency | CurrencyLiteral | None | Unset = UNSET,
        custom_properties: t.Any = None,
        custom_taxes: t.Sequence[CustomTaxRate | CustomTaxRateParam]
        | None
        | Unset = UNSET,
        customer_type: CustomerType | CustomerTypeLiteral | None | Unset = UNSET,
        electronic_address: ElectronicAddress
        | ElectronicAddressParam
        | None
        | Unset = UNSET,
        exemption_reason: str | None | Unset = UNSET,
        first_name: str | None | Unset = UNSET,
        invoicing_emails: builtins.list[str] | None | Unset = UNSET,
        invoicing_entity_id: InvoicingEntityId | None | Unset = UNSET,
        invoicing_language: str | None | Unset = UNSET,
        is_tax_exempt: bool | None | Unset = UNSET,
        last_name: str | None | Unset = UNSET,
        legal_number: str | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        phone: str | None | Unset = UNSET,
        preferred_locales: builtins.list[str] | None | Unset = UNSET,
        shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET,
        vat_number: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Patch customer

        Partially update a customer. Only provided fields will be updated.

        :param buyer_reference: BT-10 — the reference the buyer routes invoices by (a Leitweg-ID for German public bodies). Required by XRechnung.
        :param custom_properties: Partial update of custom property values (merge; send a key with `null` to remove it). Omit to leave unchanged.
        :param electronic_address: BT-49 — where the buyer receives e-invoices. Omit to leave it unchanged; an empty `scheme` and `value` clear it.
        :param exemption_reason: Free-text legal exemption mention surfaced on exempt invoices.
        :param invoicing_language: Deprecated: use `preferred_locales`. Applied only when `preferred_locales` is absent.
        :param legal_number: BT-47 — the buyer's national register identifier (SIREN/SIRET, HRB).
        :param preferred_locales: Preferred document languages, most-preferred first (BCP-47 tags, e.g. `["fr-FR", "en"]`); overrides the invoicing entity default. Omit to leave unchanged, send `[]` to reset to that default."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v1/customers/{id_or_alias}",
                path_params={
                    "id_or_alias": id_or_alias,
                },
                json_body=to_json_value(
                    CustomerPatchRequest(
                        alias=alias,
                        billing_address=billing_address,
                        billing_email=billing_email,
                        buyer_reference=buyer_reference,
                        currency=currency,
                        custom_properties=custom_properties,
                        custom_taxes=custom_taxes,
                        customer_type=customer_type,
                        electronic_address=electronic_address,
                        exemption_reason=exemption_reason,
                        first_name=first_name,
                        invoicing_emails=invoicing_emails,
                        invoicing_entity_id=invoicing_entity_id,
                        invoicing_language=invoicing_language,
                        is_tax_exempt=is_tax_exempt,
                        last_name=last_name,
                        legal_number=legal_number,
                        name=name,
                        phone=phone,
                        preferred_locales=preferred_locales,
                        shipping_address=shipping_address,
                        vat_number=vat_number,
                    ),
                    CustomerPatchRequest,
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
        return decode_response(response, Customer)

    async def list_entitlements(
        self,
        id_or_alias: str,
        *,
        resources: dict[str, str] | None = None,
        if_none_match: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EntitlementSnapshot:
        """List customer entitlements

        Every feature with a row in force, with its levels: the customer, and the resource named by
        `resources`, each with its value, usage and policy. The `ETag` header changes with the values, not the usage: send it
        back as `If-None-Match` to get a 304 while nothing changed. A level whose usage cannot be read
        has no `used`, and the warning `usage_unavailable`.

        :param resources: At most one resource, as `resources[<key>]=<value>`
        :param if_none_match: The `ETag` of a previous answer"""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v1/customers/{id_or_alias}/entitlements",
                path_params={
                    "id_or_alias": id_or_alias,
                },
                query_params=serialize_query_params(
                    {
                        "resources": resources,
                    },
                    structured=("resources",),
                    deep_object=("resources",),
                ),
                header_params={
                    "If-None-Match": header_value(if_none_match),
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
        return decode_response(response, EntitlementSnapshot)

    async def create_portal_token(
        self,
        id_or_alias: str,
        *,
        attributes: dict[str, str] | None | Unset = UNSET,
        expires_in_seconds: int | None | Unset = UNSET,
        resources: dict[str, str] | None | Unset = UNSET,
        scopes: t.Sequence[CustomerPortalScope | CustomerPortalScopeLiteral]
        | None
        | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomerPortalTokenResponse:
        """Generate a portal token for a customer

        Generates an opaque token that grants access to the customer portal. A call may return the
        token of an earlier call with the same scopes, with up to 10% less lifetime: rely on `expires_at`.
        The token can be used to access invoices, payment methods, and other portal features.

        :param attributes: Attributes of that resource the token asserts, e.g. `{"site.environment": "staging"}`.
        :param expires_in_seconds: Token lifetime in seconds. Defaults to 86400 (24 hours). Must be between 60 and 2592000 (30 days).
        :param resources: The one resource the token's entitlement checks are for, by one of its type's keys, e.g. `{"site_id": "s1"}`. The client API refuses any other; without it, the customer only.
        :param scopes: Scopes granted to the token. Defaults to `["read", "manage"]`. Use `["read"]` for tokens that only read billing state, e.g. to gate features in a browser."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v1/customers/{id_or_alias}/portal-token",
                path_params={
                    "id_or_alias": id_or_alias,
                },
                json_body=to_json_value(
                    CustomerPortalTokenRequest(
                        attributes=attributes,
                        expires_in_seconds=expires_in_seconds,
                        resources=resources,
                        scopes=scopes,
                    ),
                    CustomerPortalTokenRequest,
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
        return decode_response(response, CustomerPortalTokenResponse)

    async def unarchive(
        self,
        id_or_alias: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Restore an archived customer"""
        await self._request(
            ApiRequest(
                method="post",
                path="/api/v1/customers/{id_or_alias}/unarchive",
                path_params={
                    "id_or_alias": id_or_alias,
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


class AsyncCustomersWithRawResponse:
    """The methods of :class:`AsyncCustomers`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCustomers) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.replace = async_to_raw_response_wrapper(resource.replace)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.list_entitlements = async_to_raw_response_wrapper(
            resource.list_entitlements
        )
        self.create_portal_token = async_to_raw_response_wrapper(
            resource.create_portal_token
        )
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class Customers(ApiBaseSync):
    """Customers API."""

    @property
    def with_raw_response(self) -> CustomersWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CustomersWithRawResponse(self)

    def list(
        self,
        *,
        order_by: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        search: str | None = None,
        archived: bool | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomersListPage:
        """List customers with optional pagination and search filtering.

        :param order_by: Sort order. Format: `column.direction`. Allowed columns: `name`, `email`, `alias`, `created_at`. Direction: `asc` or `desc`. Default: `created_at.desc`.
        :param page: Page number (0-indexed)
        :param per_page: Number of items per page
        :param archived: Flattened into the list's query, a value reads as text: parsed from it."""

        def fetch(page_param: int | None) -> CustomerListResponse:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v1/customers",
                    query_params=serialize_query_params(
                        {
                            "order_by": order_by,
                            "page": page_param,
                            "per_page": per_page,
                            "search": search,
                            "archived": archived,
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
            return decode_response(response, CustomerListResponse)

        paging = PagePaging[CustomerListResponse, Customer](
            items=lambda body: body.data,
            total_pages=lambda body: step(
                body.pagination_meta, lambda v: v.total_pages
            ),
            first_page=0,
        )
        return CustomersListPage._first(fetch, page, paging)

    def create(
        self,
        *,
        alias: str | None | Unset = UNSET,
        billing_address: Address | AddressParam | None | Unset = UNSET,
        billing_email: str | None | Unset = UNSET,
        buyer_reference: str | None | Unset = UNSET,
        connected_account_id: str | None | Unset = UNSET,
        currency: Currency | CurrencyLiteral | None | Unset = UNSET,
        custom_properties: t.Any = None,
        custom_taxes: t.Sequence[CustomTaxRate | CustomTaxRateParam] | None = None,
        customer_type: CustomerType | CustomerTypeLiteral | None = None,
        electronic_address: ElectronicAddress
        | ElectronicAddressParam
        | None
        | Unset = UNSET,
        exemption_reason: str | None | Unset = UNSET,
        first_name: str | None | Unset = UNSET,
        invoicing_emails: builtins.list[str] | None = None,
        invoicing_entity_id: InvoicingEntityId | None | Unset = UNSET,
        invoicing_language: str | None | Unset = UNSET,
        is_tax_exempt: bool | None | Unset = UNSET,
        last_name: str | None | Unset = UNSET,
        legal_number: str | None | Unset = UNSET,
        name: str | None = None,
        phone: str | None | Unset = UNSET,
        preferred_locales: builtins.list[str] | None | Unset = UNSET,
        shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET,
        signup_product_family_id: str | None | Unset = UNSET,
        subscribe_to_signup_plan: bool | None = None,
        vat_number: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Create customer

        :param buyer_reference: BT-10 — the reference the buyer routes invoices by (a Leitweg-ID for German public bodies). Required by XRechnung.
        :param currency: One of the tenant's currencies. Omitted: the first subscription, invoice or wallet credit sets it.
        :param custom_properties: User-defined custom property values, keyed by definition `key`. Validated against the tenant's `CUSTOMER` property definitions. Omit to leave unset.
        :param customer_type: `INDIVIDUAL` requires `first_name`, `last_name`, and a billing-address country.
        :param electronic_address: BT-49 — where the buyer receives e-invoices.
        :param exemption_reason: Free-text legal exemption mention surfaced on exempt invoices.
        :param invoicing_language: Deprecated: use `preferred_locales`. Applied only when `preferred_locales` is absent.
        :param legal_number: BT-47 — the buyer's national register identifier (SIREN/SIRET, HRB).
        :param name: Required for `COMPANY`. Ignored for `INDIVIDUAL`: derived from `first_name` + `last_name`.
        :param preferred_locales: Preferred document languages, most-preferred first (BCP-47 tags, e.g. `["fr-FR", "en"]`); overrides the invoicing entity default. The first one the renderer has a template for wins, so an unsupported entry alongside a supported one just falls through; a list of only unsupported ones is rejected.
        :param subscribe_to_signup_plan: Subscribes the customer to the sign-up plan of `signup_product_family_id`, or of the only product line that has one. Needs the customer portal's self-service."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v1/customers",
                json_body=to_json_value(
                    CustomerCreateRequest(
                        alias=alias,
                        billing_address=billing_address,
                        billing_email=billing_email,
                        buyer_reference=buyer_reference,
                        connected_account_id=connected_account_id,
                        currency=currency,
                        custom_properties=custom_properties,
                        custom_taxes=custom_taxes,
                        customer_type=customer_type,
                        electronic_address=electronic_address,
                        exemption_reason=exemption_reason,
                        first_name=first_name,
                        invoicing_emails=invoicing_emails,
                        invoicing_entity_id=invoicing_entity_id,
                        invoicing_language=invoicing_language,
                        is_tax_exempt=is_tax_exempt,
                        last_name=last_name,
                        legal_number=legal_number,
                        name=name,
                        phone=phone,
                        preferred_locales=preferred_locales,
                        shipping_address=shipping_address,
                        signup_product_family_id=signup_product_family_id,
                        subscribe_to_signup_plan=subscribe_to_signup_plan,
                        vat_number=vat_number,
                    ),
                    CustomerCreateRequest,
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
        return decode_response(response, Customer)

    def retrieve(
        self,
        id_or_alias: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Get customer

        Retrieve a single customer by ID or alias."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v1/customers/{id_or_alias}",
                path_params={
                    "id_or_alias": id_or_alias,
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
        return decode_response(response, Customer)

    def replace(
        self,
        id_or_alias: str,
        *,
        custom_taxes: t.Sequence[CustomTaxRate | CustomTaxRateParam],
        invoicing_emails: builtins.list[str],
        invoicing_entity_id: InvoicingEntityId,
        alias: str | None | Unset = UNSET,
        billing_address: Address | AddressParam | None | Unset = UNSET,
        billing_email: str | None | Unset = UNSET,
        buyer_reference: str | None | Unset = UNSET,
        currency: Currency | CurrencyLiteral | None | Unset = UNSET,
        custom_properties: t.Any = None,
        customer_type: CustomerType | CustomerTypeLiteral | None | Unset = UNSET,
        electronic_address: ElectronicAddress
        | ElectronicAddressParam
        | None
        | Unset = UNSET,
        exemption_reason: str | None | Unset = UNSET,
        first_name: str | None | Unset = UNSET,
        invoicing_language: str | None | Unset = UNSET,
        is_tax_exempt: bool | None | Unset = UNSET,
        last_name: str | None | Unset = UNSET,
        legal_number: str | None | Unset = UNSET,
        name: str | None = None,
        phone: str | None | Unset = UNSET,
        preferred_locales: builtins.list[str] | None | Unset = UNSET,
        shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET,
        vat_number: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Update customer

        :param buyer_reference: BT-10 — the reference the buyer routes invoices by (a Leitweg-ID for German public bodies). Required by XRechnung.
        :param currency: Omit to keep the stored value. Fixed once the customer has a live subscription, a finalized invoice or credits in it; never removed.
        :param custom_properties: User-defined custom property values (full replace). Omit to leave unchanged.
        :param customer_type: `INDIVIDUAL` requires `first_name`, `last_name`, and a billing-address country. Omit to keep the stored type — a full replace never silently reclassifies a customer.
        :param electronic_address: BT-49 — where the buyer receives e-invoices. A full replace: omit it to clear it.
        :param exemption_reason: Free-text legal exemption mention surfaced on exempt invoices.
        :param first_name: Omit to keep the stored value (a full replace does not blank a person's name).
        :param invoicing_language: Deprecated: use `preferred_locales`. Applied only when `preferred_locales` is absent.
        :param legal_number: BT-47 — the buyer's national register identifier (SIREN/SIRET, HRB).
        :param name: Required for `COMPANY`. Ignored for `INDIVIDUAL`: derived from `first_name` + `last_name`.
        :param preferred_locales: Preferred document languages, most-preferred first (BCP-47 tags, e.g. `["fr-FR", "en"]`); overrides the invoicing entity default. Omit or send `[]` to reset to that default (full-replace update)."""
        response = self._request(
            ApiRequest(
                method="put",
                path="/api/v1/customers/{id_or_alias}",
                path_params={
                    "id_or_alias": id_or_alias,
                },
                json_body=to_json_value(
                    CustomerUpdateRequest(
                        alias=alias,
                        billing_address=billing_address,
                        billing_email=billing_email,
                        buyer_reference=buyer_reference,
                        currency=currency,
                        custom_properties=custom_properties,
                        custom_taxes=custom_taxes,
                        customer_type=customer_type,
                        electronic_address=electronic_address,
                        exemption_reason=exemption_reason,
                        first_name=first_name,
                        invoicing_emails=invoicing_emails,
                        invoicing_entity_id=invoicing_entity_id,
                        invoicing_language=invoicing_language,
                        is_tax_exempt=is_tax_exempt,
                        last_name=last_name,
                        legal_number=legal_number,
                        name=name,
                        phone=phone,
                        preferred_locales=preferred_locales,
                        shipping_address=shipping_address,
                        vat_number=vat_number,
                    ),
                    CustomerUpdateRequest,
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
        return decode_response(response, Customer)

    def archive(
        self,
        id_or_alias: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Archive a customer

        No linked entity will be deleted. You need to terminate all active subscriptions before archiving a customer, or the call will fail."""
        self._request(
            ApiRequest(
                method="delete",
                path="/api/v1/customers/{id_or_alias}",
                path_params={
                    "id_or_alias": id_or_alias,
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

    def update(
        self,
        id_or_alias: str,
        *,
        alias: str | None | Unset = UNSET,
        billing_address: Address | AddressParam | None | Unset = UNSET,
        billing_email: str | None | Unset = UNSET,
        buyer_reference: str | None | Unset = UNSET,
        currency: Currency | CurrencyLiteral | None | Unset = UNSET,
        custom_properties: t.Any = None,
        custom_taxes: t.Sequence[CustomTaxRate | CustomTaxRateParam]
        | None
        | Unset = UNSET,
        customer_type: CustomerType | CustomerTypeLiteral | None | Unset = UNSET,
        electronic_address: ElectronicAddress
        | ElectronicAddressParam
        | None
        | Unset = UNSET,
        exemption_reason: str | None | Unset = UNSET,
        first_name: str | None | Unset = UNSET,
        invoicing_emails: builtins.list[str] | None | Unset = UNSET,
        invoicing_entity_id: InvoicingEntityId | None | Unset = UNSET,
        invoicing_language: str | None | Unset = UNSET,
        is_tax_exempt: bool | None | Unset = UNSET,
        last_name: str | None | Unset = UNSET,
        legal_number: str | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        phone: str | None | Unset = UNSET,
        preferred_locales: builtins.list[str] | None | Unset = UNSET,
        shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET,
        vat_number: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Customer:
        """Patch customer

        Partially update a customer. Only provided fields will be updated.

        :param buyer_reference: BT-10 — the reference the buyer routes invoices by (a Leitweg-ID for German public bodies). Required by XRechnung.
        :param custom_properties: Partial update of custom property values (merge; send a key with `null` to remove it). Omit to leave unchanged.
        :param electronic_address: BT-49 — where the buyer receives e-invoices. Omit to leave it unchanged; an empty `scheme` and `value` clear it.
        :param exemption_reason: Free-text legal exemption mention surfaced on exempt invoices.
        :param invoicing_language: Deprecated: use `preferred_locales`. Applied only when `preferred_locales` is absent.
        :param legal_number: BT-47 — the buyer's national register identifier (SIREN/SIRET, HRB).
        :param preferred_locales: Preferred document languages, most-preferred first (BCP-47 tags, e.g. `["fr-FR", "en"]`); overrides the invoicing entity default. Omit to leave unchanged, send `[]` to reset to that default."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v1/customers/{id_or_alias}",
                path_params={
                    "id_or_alias": id_or_alias,
                },
                json_body=to_json_value(
                    CustomerPatchRequest(
                        alias=alias,
                        billing_address=billing_address,
                        billing_email=billing_email,
                        buyer_reference=buyer_reference,
                        currency=currency,
                        custom_properties=custom_properties,
                        custom_taxes=custom_taxes,
                        customer_type=customer_type,
                        electronic_address=electronic_address,
                        exemption_reason=exemption_reason,
                        first_name=first_name,
                        invoicing_emails=invoicing_emails,
                        invoicing_entity_id=invoicing_entity_id,
                        invoicing_language=invoicing_language,
                        is_tax_exempt=is_tax_exempt,
                        last_name=last_name,
                        legal_number=legal_number,
                        name=name,
                        phone=phone,
                        preferred_locales=preferred_locales,
                        shipping_address=shipping_address,
                        vat_number=vat_number,
                    ),
                    CustomerPatchRequest,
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
        return decode_response(response, Customer)

    def list_entitlements(
        self,
        id_or_alias: str,
        *,
        resources: dict[str, str] | None = None,
        if_none_match: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> EntitlementSnapshot:
        """List customer entitlements

        Every feature with a row in force, with its levels: the customer, and the resource named by
        `resources`, each with its value, usage and policy. The `ETag` header changes with the values, not the usage: send it
        back as `If-None-Match` to get a 304 while nothing changed. A level whose usage cannot be read
        has no `used`, and the warning `usage_unavailable`.

        :param resources: At most one resource, as `resources[<key>]=<value>`
        :param if_none_match: The `ETag` of a previous answer"""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v1/customers/{id_or_alias}/entitlements",
                path_params={
                    "id_or_alias": id_or_alias,
                },
                query_params=serialize_query_params(
                    {
                        "resources": resources,
                    },
                    structured=("resources",),
                    deep_object=("resources",),
                ),
                header_params={
                    "If-None-Match": header_value(if_none_match),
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
        return decode_response(response, EntitlementSnapshot)

    def create_portal_token(
        self,
        id_or_alias: str,
        *,
        attributes: dict[str, str] | None | Unset = UNSET,
        expires_in_seconds: int | None | Unset = UNSET,
        resources: dict[str, str] | None | Unset = UNSET,
        scopes: t.Sequence[CustomerPortalScope | CustomerPortalScopeLiteral]
        | None
        | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomerPortalTokenResponse:
        """Generate a portal token for a customer

        Generates an opaque token that grants access to the customer portal. A call may return the
        token of an earlier call with the same scopes, with up to 10% less lifetime: rely on `expires_at`.
        The token can be used to access invoices, payment methods, and other portal features.

        :param attributes: Attributes of that resource the token asserts, e.g. `{"site.environment": "staging"}`.
        :param expires_in_seconds: Token lifetime in seconds. Defaults to 86400 (24 hours). Must be between 60 and 2592000 (30 days).
        :param resources: The one resource the token's entitlement checks are for, by one of its type's keys, e.g. `{"site_id": "s1"}`. The client API refuses any other; without it, the customer only.
        :param scopes: Scopes granted to the token. Defaults to `["read", "manage"]`. Use `["read"]` for tokens that only read billing state, e.g. to gate features in a browser."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v1/customers/{id_or_alias}/portal-token",
                path_params={
                    "id_or_alias": id_or_alias,
                },
                json_body=to_json_value(
                    CustomerPortalTokenRequest(
                        attributes=attributes,
                        expires_in_seconds=expires_in_seconds,
                        resources=resources,
                        scopes=scopes,
                    ),
                    CustomerPortalTokenRequest,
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
        return decode_response(response, CustomerPortalTokenResponse)

    def unarchive(
        self,
        id_or_alias: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Restore an archived customer"""
        self._request(
            ApiRequest(
                method="post",
                path="/api/v1/customers/{id_or_alias}/unarchive",
                path_params={
                    "id_or_alias": id_or_alias,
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


class CustomersWithRawResponse:
    """The methods of :class:`Customers`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Customers) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.replace = to_raw_response_wrapper(resource.replace)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.update = to_raw_response_wrapper(resource.update)
        self.list_entitlements = to_raw_response_wrapper(resource.list_entitlements)
        self.create_portal_token = to_raw_response_wrapper(resource.create_portal_token)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
