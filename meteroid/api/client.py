# this file is @generated
"""Meteroid API client."""

from __future__ import annotations

import dataclasses
import functools
import os
import typing as t

import httpx

from ..serialization import UNSET, Unset
from ._auth import SecurityScheme, TokenProvider
from .common import DEFAULT_MAX_RETRIES, DEFAULT_TIMEOUT, Configuration, Timeout
from .middleware import AsyncMiddleware, SyncMiddleware

# Each resource's module is imported the first time it is used.
if t.TYPE_CHECKING:
    from .add_ons import (
        AddOns,
        AddOnsWithRawResponse,
        AsyncAddOns,
        AsyncAddOnsWithRawResponse,
    )
    from .adoption import (
        Adoption,
        AdoptionWithRawResponse,
        AsyncAdoption,
        AsyncAdoptionWithRawResponse,
    )
    from .ai import (
        Ai,
        AiWithRawResponse,
        AsyncAi,
        AsyncAiWithRawResponse,
    )
    from .cancellation_flow import (
        AsyncCancellationFlow,
        AsyncCancellationFlowWithRawResponse,
        CancellationFlow,
        CancellationFlowWithRawResponse,
    )
    from .checkout_sessions import (
        AsyncCheckoutSessions,
        AsyncCheckoutSessionsWithRawResponse,
        CheckoutSessions,
        CheckoutSessionsWithRawResponse,
    )
    from .connected_accounts import (
        AsyncConnectedAccounts,
        AsyncConnectedAccountsWithRawResponse,
        ConnectedAccounts,
        ConnectedAccountsWithRawResponse,
    )
    from .coupons import (
        AsyncCoupons,
        AsyncCouponsWithRawResponse,
        Coupons,
        CouponsWithRawResponse,
    )
    from .credit_notes import (
        AsyncCreditNotes,
        AsyncCreditNotesWithRawResponse,
        CreditNotes,
        CreditNotesWithRawResponse,
    )
    from .credit_units import (
        AsyncCreditUnits,
        AsyncCreditUnitsWithRawResponse,
        CreditUnits,
        CreditUnitsWithRawResponse,
    )
    from .credits import (
        AsyncCredits,
        AsyncCreditsWithRawResponse,
        Credits,
        CreditsWithRawResponse,
    )
    from .custom_property_definitions import (
        AsyncCustomPropertyDefinitions,
        AsyncCustomPropertyDefinitionsWithRawResponse,
        CustomPropertyDefinitions,
        CustomPropertyDefinitionsWithRawResponse,
    )
    from .customers import (
        AsyncCustomers,
        AsyncCustomersWithRawResponse,
        Customers,
        CustomersWithRawResponse,
    )
    from .entitlements import (
        AsyncEntitlements,
        AsyncEntitlementsWithRawResponse,
        Entitlements,
        EntitlementsWithRawResponse,
    )
    from .events import (
        AsyncEvents,
        AsyncEventsWithRawResponse,
        Events,
        EventsWithRawResponse,
    )
    from .feature_requests import (
        AsyncFeatureRequests,
        AsyncFeatureRequestsWithRawResponse,
        FeatureRequests,
        FeatureRequestsWithRawResponse,
    )
    from .features import (
        AsyncFeatures,
        AsyncFeaturesWithRawResponse,
        Features,
        FeaturesWithRawResponse,
    )
    from .invoices import (
        AsyncInvoices,
        AsyncInvoicesWithRawResponse,
        Invoices,
        InvoicesWithRawResponse,
    )
    from .invoicing_entities import (
        AsyncInvoicingEntities,
        AsyncInvoicingEntitiesWithRawResponse,
        InvoicingEntities,
        InvoicingEntitiesWithRawResponse,
    )
    from .licenses import (
        AsyncLicenses,
        AsyncLicensesWithRawResponse,
        Licenses,
        LicensesWithRawResponse,
    )
    from .managed_quantities import (
        AsyncManagedQuantities,
        AsyncManagedQuantitiesWithRawResponse,
        ManagedQuantities,
        ManagedQuantitiesWithRawResponse,
    )
    from .me import (
        AsyncMe,
        AsyncMeWithRawResponse,
        Me,
        MeWithRawResponse,
    )
    from .metrics import (
        AsyncMetrics,
        AsyncMetricsWithRawResponse,
        Metrics,
        MetricsWithRawResponse,
    )
    from .oauth_apps import (
        AsyncOauthApps,
        AsyncOauthAppsWithRawResponse,
        OauthApps,
        OauthAppsWithRawResponse,
    )
    from .offers import (
        AsyncOffers,
        AsyncOffersWithRawResponse,
        Offers,
        OffersWithRawResponse,
    )
    from .plans import (
        AsyncPlans,
        AsyncPlansWithRawResponse,
        Plans,
        PlansWithRawResponse,
    )
    from .pricing_pages import (
        AsyncPricingPages,
        AsyncPricingPagesWithRawResponse,
        PricingPages,
        PricingPagesWithRawResponse,
    )
    from .product_families import (
        AsyncProductFamilies,
        AsyncProductFamiliesWithRawResponse,
        ProductFamilies,
        ProductFamiliesWithRawResponse,
    )
    from .products import (
        AsyncProducts,
        AsyncProductsWithRawResponse,
        Products,
        ProductsWithRawResponse,
    )
    from .quotes import (
        AsyncQuotes,
        AsyncQuotesWithRawResponse,
        Quotes,
        QuotesWithRawResponse,
    )
    from .rate_cards import (
        AsyncRateCards,
        AsyncRateCardsWithRawResponse,
        RateCards,
        RateCardsWithRawResponse,
    )
    from .resource_types import (
        AsyncResourceTypes,
        AsyncResourceTypesWithRawResponse,
        ResourceTypes,
        ResourceTypesWithRawResponse,
    )
    from .resources import (
        AsyncResources,
        AsyncResourcesWithRawResponse,
        Resources,
        ResourcesWithRawResponse,
    )
    from .rollouts import (
        AsyncRollouts,
        AsyncRolloutsWithRawResponse,
        Rollouts,
        RolloutsWithRawResponse,
    )
    from .spend_limits import (
        AsyncSpendLimits,
        AsyncSpendLimitsWithRawResponse,
        SpendLimits,
        SpendLimitsWithRawResponse,
    )
    from .subscriptions import (
        AsyncSubscriptions,
        AsyncSubscriptionsWithRawResponse,
        Subscriptions,
        SubscriptionsWithRawResponse,
    )
    from .tenant_api import (
        AsyncTenantApi,
        AsyncTenantApiWithRawResponse,
        TenantApi,
        TenantApiWithRawResponse,
    )
    from .usage import (
        AsyncUsage,
        AsyncUsageWithRawResponse,
        Usage,
        UsageWithRawResponse,
    )
    from .webhooks import (
        AsyncWebhooks,
        AsyncWebhooksWithRawResponse,
        Webhooks,
        WebhooksWithRawResponse,
    )

__all__ = [
    "AsyncMeteroid",
    "AsyncMeteroidWithRawResponse",
    "Meteroid",
    "MeteroidWithRawResponse",
]

DEFAULT_BASE_URL = "https://api.meteroid.com"


SECURITY_SCHEMES: dict[str, SecurityScheme] = {
    "bearer_auth": SecurityScheme("bearer"),
}


def _configuration(
    *,
    api_key: str | None,
    base_url: str | httpx.URL | None,
    timeout: Timeout | Unset,
    max_retries: int | None,
    default_headers: t.Mapping[str, str] | None,
    token_provider: TokenProvider | None,
) -> Configuration:
    """The configuration of a client: its arguments, else the environment."""
    base_url = base_url or os.environ.get("METEROID_BASE_URL") or DEFAULT_BASE_URL
    return Configuration(
        base_path=str(base_url).rstrip("/"),
        bearer_access_token=api_key
        if api_key is not None
        else os.environ.get("METEROID_API_KEY"),
        token_provider=token_provider,
        security_schemes=SECURITY_SCHEMES,
        security=[["bearer_auth"]],
        timeout=DEFAULT_TIMEOUT if isinstance(timeout, Unset) else timeout,
        max_retries=DEFAULT_MAX_RETRIES if max_retries is None else max_retries,
        default_headers=dict(default_headers or {}),
    )


class Meteroid:
    """Meteroid API client.

    Credentials and the base URL default to the ``METEROID_API_KEY`` and
    ``METEROID_BASE_URL`` environment variables.

    Example
    -------
    ::

        from meteroid import Meteroid

        client = Meteroid(api_key="your-api-key")
        # Access the generated resources through client.
    """

    _cfg: Configuration
    _httpx_client: httpx.Client
    _owns_httpx_client: bool

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
        default_headers: t.Mapping[str, str] | None = None,
        http_client: httpx.Client | None = None,
        token_provider: TokenProvider | None = None,
        middleware: t.Sequence[SyncMiddleware] | None = None,
    ) -> None:
        """Creates a client.

        :param api_key: The token of the API, read from ``METEROID_API_KEY`` when ``None``.
        :param base_url: Defaults to ``METEROID_BASE_URL``, else ``https://api.meteroid.com``.
        :param timeout: Of each attempt, in seconds (60 by default); ``None`` waits.
        :param max_retries: Retries of a failed idempotent request (2 by default).
        :param default_headers: Sent with every request.
        :param http_client: The ``httpx`` client to send requests with, left open by :meth:`close`.
        :param token_provider: Called before each request for a fresh bearer token,
            such as an OAuth2 access token; it wins over ``api_key``.
        :param middleware: Wraps every HTTP attempt: caching, logging, signing.
        """
        self._cfg = _configuration(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
            token_provider=token_provider,
        )
        self._cfg.middleware = list(middleware or ())
        self._owns_httpx_client = http_client is None
        self._httpx_client = (
            http_client
            if http_client is not None
            else httpx.Client(timeout=self._cfg.timeout)
        )

    def with_options(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
        default_headers: t.Mapping[str, str] | None = None,
    ) -> Meteroid:
        """A copy of this client with these options changed, sharing its connection pool.

        ``client.with_options(max_retries=0).items.list()`` changes them for one call.
        """
        cfg = dataclasses.replace(self._cfg)
        if api_key is not None:
            cfg.bearer_access_token = api_key
        if base_url is not None:
            cfg.base_path = str(base_url).rstrip("/")
        if not isinstance(timeout, Unset):
            cfg.timeout = timeout
        if max_retries is not None:
            cfg.max_retries = max_retries
        if default_headers is not None:
            cfg.default_headers = {**cfg.default_headers, **default_headers}
        clone = Meteroid.__new__(Meteroid)
        clone._cfg = cfg
        clone._httpx_client = self._httpx_client
        clone._owns_httpx_client = False
        return clone

    @property
    def with_raw_response(self) -> MeteroidWithRawResponse:
        """The resources, whose methods return an :class:`APIResponse` with the status and headers."""
        return MeteroidWithRawResponse(self)

    def close(self) -> None:
        """Closes the connection pool, unless it is the ``http_client`` given."""
        if self._owns_httpx_client:
            self._httpx_client.close()

    def __enter__(self) -> Meteroid:
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()

    @functools.cached_property
    def add_ons(self) -> AddOns:
        """The add ons API."""
        from .add_ons import AddOns

        return AddOns(self._cfg, self._httpx_client)

    @functools.cached_property
    def adoption(self) -> Adoption:
        """The adoption API."""
        from .adoption import Adoption

        return Adoption(self._cfg, self._httpx_client)

    @functools.cached_property
    def ai(self) -> Ai:
        """The ai API."""
        from .ai import Ai

        return Ai(self._cfg, self._httpx_client)

    @functools.cached_property
    def cancellation_flow(self) -> CancellationFlow:
        """The cancellation flow API."""
        from .cancellation_flow import CancellationFlow

        return CancellationFlow(self._cfg, self._httpx_client)

    @functools.cached_property
    def checkout_sessions(self) -> CheckoutSessions:
        """The checkout sessions API."""
        from .checkout_sessions import CheckoutSessions

        return CheckoutSessions(self._cfg, self._httpx_client)

    @functools.cached_property
    def connected_accounts(self) -> ConnectedAccounts:
        """The connected accounts API."""
        from .connected_accounts import ConnectedAccounts

        return ConnectedAccounts(self._cfg, self._httpx_client)

    @functools.cached_property
    def coupons(self) -> Coupons:
        """The coupons API."""
        from .coupons import Coupons

        return Coupons(self._cfg, self._httpx_client)

    @functools.cached_property
    def credit_notes(self) -> CreditNotes:
        """The credit notes API."""
        from .credit_notes import CreditNotes

        return CreditNotes(self._cfg, self._httpx_client)

    @functools.cached_property
    def credit_units(self) -> CreditUnits:
        """The credit units API."""
        from .credit_units import CreditUnits

        return CreditUnits(self._cfg, self._httpx_client)

    @functools.cached_property
    def credits(self) -> Credits:
        """The credits API."""
        from .credits import Credits

        return Credits(self._cfg, self._httpx_client)

    @functools.cached_property
    def custom_property_definitions(self) -> CustomPropertyDefinitions:
        """The custom property definitions API."""
        from .custom_property_definitions import CustomPropertyDefinitions

        return CustomPropertyDefinitions(self._cfg, self._httpx_client)

    @functools.cached_property
    def customers(self) -> Customers:
        """The customers API."""
        from .customers import Customers

        return Customers(self._cfg, self._httpx_client)

    @functools.cached_property
    def entitlements(self) -> Entitlements:
        """The entitlements API."""
        from .entitlements import Entitlements

        return Entitlements(self._cfg, self._httpx_client)

    @functools.cached_property
    def events(self) -> Events:
        """The events API."""
        from .events import Events

        return Events(self._cfg, self._httpx_client)

    @functools.cached_property
    def feature_requests(self) -> FeatureRequests:
        """The feature requests API."""
        from .feature_requests import FeatureRequests

        return FeatureRequests(self._cfg, self._httpx_client)

    @functools.cached_property
    def features(self) -> Features:
        """The features API."""
        from .features import Features

        return Features(self._cfg, self._httpx_client)

    @functools.cached_property
    def invoices(self) -> Invoices:
        """The invoices API."""
        from .invoices import Invoices

        return Invoices(self._cfg, self._httpx_client)

    @functools.cached_property
    def invoicing_entities(self) -> InvoicingEntities:
        """The invoicing entities API."""
        from .invoicing_entities import InvoicingEntities

        return InvoicingEntities(self._cfg, self._httpx_client)

    @functools.cached_property
    def licenses(self) -> Licenses:
        """The licenses API."""
        from .licenses import Licenses

        return Licenses(self._cfg, self._httpx_client)

    @functools.cached_property
    def managed_quantities(self) -> ManagedQuantities:
        """The managed quantities API."""
        from .managed_quantities import ManagedQuantities

        return ManagedQuantities(self._cfg, self._httpx_client)

    @functools.cached_property
    def me(self) -> Me:
        """The me API."""
        from .me import Me

        return Me(self._cfg, self._httpx_client)

    @functools.cached_property
    def metrics(self) -> Metrics:
        """The metrics API."""
        from .metrics import Metrics

        return Metrics(self._cfg, self._httpx_client)

    @functools.cached_property
    def oauth_apps(self) -> OauthApps:
        """The oauth apps API."""
        from .oauth_apps import OauthApps

        return OauthApps(self._cfg, self._httpx_client)

    @functools.cached_property
    def offers(self) -> Offers:
        """The offers API."""
        from .offers import Offers

        return Offers(self._cfg, self._httpx_client)

    @functools.cached_property
    def plans(self) -> Plans:
        """The plans API."""
        from .plans import Plans

        return Plans(self._cfg, self._httpx_client)

    @functools.cached_property
    def pricing_pages(self) -> PricingPages:
        """The pricing pages API."""
        from .pricing_pages import PricingPages

        return PricingPages(self._cfg, self._httpx_client)

    @functools.cached_property
    def product_families(self) -> ProductFamilies:
        """The product families API."""
        from .product_families import ProductFamilies

        return ProductFamilies(self._cfg, self._httpx_client)

    @functools.cached_property
    def products(self) -> Products:
        """The products API."""
        from .products import Products

        return Products(self._cfg, self._httpx_client)

    @functools.cached_property
    def quotes(self) -> Quotes:
        """The quotes API."""
        from .quotes import Quotes

        return Quotes(self._cfg, self._httpx_client)

    @functools.cached_property
    def rate_cards(self) -> RateCards:
        """The rate cards API."""
        from .rate_cards import RateCards

        return RateCards(self._cfg, self._httpx_client)

    @functools.cached_property
    def resource_types(self) -> ResourceTypes:
        """The resource types API."""
        from .resource_types import ResourceTypes

        return ResourceTypes(self._cfg, self._httpx_client)

    @functools.cached_property
    def resources(self) -> Resources:
        """The resources API."""
        from .resources import Resources

        return Resources(self._cfg, self._httpx_client)

    @functools.cached_property
    def rollouts(self) -> Rollouts:
        """The rollouts API."""
        from .rollouts import Rollouts

        return Rollouts(self._cfg, self._httpx_client)

    @functools.cached_property
    def spend_limits(self) -> SpendLimits:
        """The spend limits API."""
        from .spend_limits import SpendLimits

        return SpendLimits(self._cfg, self._httpx_client)

    @functools.cached_property
    def subscriptions(self) -> Subscriptions:
        """The subscriptions API."""
        from .subscriptions import Subscriptions

        return Subscriptions(self._cfg, self._httpx_client)

    @functools.cached_property
    def tenant_api(self) -> TenantApi:
        """The tenant api API."""
        from .tenant_api import TenantApi

        return TenantApi(self._cfg, self._httpx_client)

    @functools.cached_property
    def usage(self) -> Usage:
        """The usage API."""
        from .usage import Usage

        return Usage(self._cfg, self._httpx_client)

    @functools.cached_property
    def webhooks(self) -> Webhooks:
        """The webhooks API."""
        from .webhooks import Webhooks

        return Webhooks(self._cfg, self._httpx_client)


class MeteroidWithRawResponse:
    """The resources of :class:`Meteroid`, whose methods return an :class:`APIResponse`."""

    def __init__(self, client: Meteroid) -> None:
        self._client = client

    @property
    def add_ons(self) -> AddOnsWithRawResponse:
        """The add ons API."""
        from .add_ons import AddOnsWithRawResponse

        return AddOnsWithRawResponse(self._client.add_ons)

    @property
    def adoption(self) -> AdoptionWithRawResponse:
        """The adoption API."""
        from .adoption import AdoptionWithRawResponse

        return AdoptionWithRawResponse(self._client.adoption)

    @property
    def ai(self) -> AiWithRawResponse:
        """The ai API."""
        from .ai import AiWithRawResponse

        return AiWithRawResponse(self._client.ai)

    @property
    def cancellation_flow(self) -> CancellationFlowWithRawResponse:
        """The cancellation flow API."""
        from .cancellation_flow import CancellationFlowWithRawResponse

        return CancellationFlowWithRawResponse(self._client.cancellation_flow)

    @property
    def checkout_sessions(self) -> CheckoutSessionsWithRawResponse:
        """The checkout sessions API."""
        from .checkout_sessions import CheckoutSessionsWithRawResponse

        return CheckoutSessionsWithRawResponse(self._client.checkout_sessions)

    @property
    def connected_accounts(self) -> ConnectedAccountsWithRawResponse:
        """The connected accounts API."""
        from .connected_accounts import ConnectedAccountsWithRawResponse

        return ConnectedAccountsWithRawResponse(self._client.connected_accounts)

    @property
    def coupons(self) -> CouponsWithRawResponse:
        """The coupons API."""
        from .coupons import CouponsWithRawResponse

        return CouponsWithRawResponse(self._client.coupons)

    @property
    def credit_notes(self) -> CreditNotesWithRawResponse:
        """The credit notes API."""
        from .credit_notes import CreditNotesWithRawResponse

        return CreditNotesWithRawResponse(self._client.credit_notes)

    @property
    def credit_units(self) -> CreditUnitsWithRawResponse:
        """The credit units API."""
        from .credit_units import CreditUnitsWithRawResponse

        return CreditUnitsWithRawResponse(self._client.credit_units)

    @property
    def credits(self) -> CreditsWithRawResponse:
        """The credits API."""
        from .credits import CreditsWithRawResponse

        return CreditsWithRawResponse(self._client.credits)

    @property
    def custom_property_definitions(self) -> CustomPropertyDefinitionsWithRawResponse:
        """The custom property definitions API."""
        from .custom_property_definitions import (
            CustomPropertyDefinitionsWithRawResponse,
        )

        return CustomPropertyDefinitionsWithRawResponse(
            self._client.custom_property_definitions
        )

    @property
    def customers(self) -> CustomersWithRawResponse:
        """The customers API."""
        from .customers import CustomersWithRawResponse

        return CustomersWithRawResponse(self._client.customers)

    @property
    def entitlements(self) -> EntitlementsWithRawResponse:
        """The entitlements API."""
        from .entitlements import EntitlementsWithRawResponse

        return EntitlementsWithRawResponse(self._client.entitlements)

    @property
    def events(self) -> EventsWithRawResponse:
        """The events API."""
        from .events import EventsWithRawResponse

        return EventsWithRawResponse(self._client.events)

    @property
    def feature_requests(self) -> FeatureRequestsWithRawResponse:
        """The feature requests API."""
        from .feature_requests import FeatureRequestsWithRawResponse

        return FeatureRequestsWithRawResponse(self._client.feature_requests)

    @property
    def features(self) -> FeaturesWithRawResponse:
        """The features API."""
        from .features import FeaturesWithRawResponse

        return FeaturesWithRawResponse(self._client.features)

    @property
    def invoices(self) -> InvoicesWithRawResponse:
        """The invoices API."""
        from .invoices import InvoicesWithRawResponse

        return InvoicesWithRawResponse(self._client.invoices)

    @property
    def invoicing_entities(self) -> InvoicingEntitiesWithRawResponse:
        """The invoicing entities API."""
        from .invoicing_entities import InvoicingEntitiesWithRawResponse

        return InvoicingEntitiesWithRawResponse(self._client.invoicing_entities)

    @property
    def licenses(self) -> LicensesWithRawResponse:
        """The licenses API."""
        from .licenses import LicensesWithRawResponse

        return LicensesWithRawResponse(self._client.licenses)

    @property
    def managed_quantities(self) -> ManagedQuantitiesWithRawResponse:
        """The managed quantities API."""
        from .managed_quantities import ManagedQuantitiesWithRawResponse

        return ManagedQuantitiesWithRawResponse(self._client.managed_quantities)

    @property
    def me(self) -> MeWithRawResponse:
        """The me API."""
        from .me import MeWithRawResponse

        return MeWithRawResponse(self._client.me)

    @property
    def metrics(self) -> MetricsWithRawResponse:
        """The metrics API."""
        from .metrics import MetricsWithRawResponse

        return MetricsWithRawResponse(self._client.metrics)

    @property
    def oauth_apps(self) -> OauthAppsWithRawResponse:
        """The oauth apps API."""
        from .oauth_apps import OauthAppsWithRawResponse

        return OauthAppsWithRawResponse(self._client.oauth_apps)

    @property
    def offers(self) -> OffersWithRawResponse:
        """The offers API."""
        from .offers import OffersWithRawResponse

        return OffersWithRawResponse(self._client.offers)

    @property
    def plans(self) -> PlansWithRawResponse:
        """The plans API."""
        from .plans import PlansWithRawResponse

        return PlansWithRawResponse(self._client.plans)

    @property
    def pricing_pages(self) -> PricingPagesWithRawResponse:
        """The pricing pages API."""
        from .pricing_pages import PricingPagesWithRawResponse

        return PricingPagesWithRawResponse(self._client.pricing_pages)

    @property
    def product_families(self) -> ProductFamiliesWithRawResponse:
        """The product families API."""
        from .product_families import ProductFamiliesWithRawResponse

        return ProductFamiliesWithRawResponse(self._client.product_families)

    @property
    def products(self) -> ProductsWithRawResponse:
        """The products API."""
        from .products import ProductsWithRawResponse

        return ProductsWithRawResponse(self._client.products)

    @property
    def quotes(self) -> QuotesWithRawResponse:
        """The quotes API."""
        from .quotes import QuotesWithRawResponse

        return QuotesWithRawResponse(self._client.quotes)

    @property
    def rate_cards(self) -> RateCardsWithRawResponse:
        """The rate cards API."""
        from .rate_cards import RateCardsWithRawResponse

        return RateCardsWithRawResponse(self._client.rate_cards)

    @property
    def resource_types(self) -> ResourceTypesWithRawResponse:
        """The resource types API."""
        from .resource_types import ResourceTypesWithRawResponse

        return ResourceTypesWithRawResponse(self._client.resource_types)

    @property
    def resources(self) -> ResourcesWithRawResponse:
        """The resources API."""
        from .resources import ResourcesWithRawResponse

        return ResourcesWithRawResponse(self._client.resources)

    @property
    def rollouts(self) -> RolloutsWithRawResponse:
        """The rollouts API."""
        from .rollouts import RolloutsWithRawResponse

        return RolloutsWithRawResponse(self._client.rollouts)

    @property
    def spend_limits(self) -> SpendLimitsWithRawResponse:
        """The spend limits API."""
        from .spend_limits import SpendLimitsWithRawResponse

        return SpendLimitsWithRawResponse(self._client.spend_limits)

    @property
    def subscriptions(self) -> SubscriptionsWithRawResponse:
        """The subscriptions API."""
        from .subscriptions import SubscriptionsWithRawResponse

        return SubscriptionsWithRawResponse(self._client.subscriptions)

    @property
    def tenant_api(self) -> TenantApiWithRawResponse:
        """The tenant api API."""
        from .tenant_api import TenantApiWithRawResponse

        return TenantApiWithRawResponse(self._client.tenant_api)

    @property
    def usage(self) -> UsageWithRawResponse:
        """The usage API."""
        from .usage import UsageWithRawResponse

        return UsageWithRawResponse(self._client.usage)

    @property
    def webhooks(self) -> WebhooksWithRawResponse:
        """The webhooks API."""
        from .webhooks import WebhooksWithRawResponse

        return WebhooksWithRawResponse(self._client.webhooks)


class AsyncMeteroid:
    """Asyncio Meteroid API client.

    Credentials and the base URL default to the ``METEROID_API_KEY`` and
    ``METEROID_BASE_URL`` environment variables.

    Example
    -------
    ::

        from meteroid import AsyncMeteroid

        async with AsyncMeteroid(api_key="your-api-key") as client:
            pass  # Access the generated resources through client.
    """

    _cfg: Configuration
    _httpx_client: httpx.AsyncClient
    _owns_httpx_client: bool

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
        default_headers: t.Mapping[str, str] | None = None,
        http_client: httpx.AsyncClient | None = None,
        token_provider: TokenProvider | None = None,
        middleware: t.Sequence[AsyncMiddleware] | None = None,
    ) -> None:
        """Creates a client.

        :param api_key: The token of the API, read from ``METEROID_API_KEY`` when ``None``.
        :param base_url: Defaults to ``METEROID_BASE_URL``, else ``https://api.meteroid.com``.
        :param timeout: Of each attempt, in seconds (60 by default); ``None`` waits.
        :param max_retries: Retries of a failed idempotent request (2 by default).
        :param default_headers: Sent with every request.
        :param http_client: The ``httpx`` client to send requests with, left open by :meth:`close`.
        :param token_provider: Called before each request for a fresh bearer token,
            such as an OAuth2 access token; it wins over ``api_key``.
        :param middleware: Wraps every HTTP attempt: caching, logging, signing.
        """
        self._cfg = _configuration(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
            token_provider=token_provider,
        )
        self._cfg.async_middleware = list(middleware or ())
        self._owns_httpx_client = http_client is None
        self._httpx_client = (
            http_client
            if http_client is not None
            else httpx.AsyncClient(timeout=self._cfg.timeout)
        )

    def with_options(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
        default_headers: t.Mapping[str, str] | None = None,
    ) -> AsyncMeteroid:
        """A copy of this client with these options changed, sharing its connection pool.

        ``client.with_options(max_retries=0).items.list()`` changes them for one call.
        """
        cfg = dataclasses.replace(self._cfg)
        if api_key is not None:
            cfg.bearer_access_token = api_key
        if base_url is not None:
            cfg.base_path = str(base_url).rstrip("/")
        if not isinstance(timeout, Unset):
            cfg.timeout = timeout
        if max_retries is not None:
            cfg.max_retries = max_retries
        if default_headers is not None:
            cfg.default_headers = {**cfg.default_headers, **default_headers}
        clone = AsyncMeteroid.__new__(AsyncMeteroid)
        clone._cfg = cfg
        clone._httpx_client = self._httpx_client
        clone._owns_httpx_client = False
        return clone

    @property
    def with_raw_response(self) -> AsyncMeteroidWithRawResponse:
        """The resources, whose methods return an :class:`APIResponse` with the status and headers."""
        return AsyncMeteroidWithRawResponse(self)

    async def aclose(self) -> None:
        """Closes the connection pool, unless it is the ``http_client`` given."""
        if self._owns_httpx_client:
            await self._httpx_client.aclose()

    async def __aenter__(self) -> AsyncMeteroid:
        return self

    async def __aexit__(self, *exc_info: object) -> None:
        await self.aclose()

    @functools.cached_property
    def add_ons(self) -> AsyncAddOns:
        """The add ons API."""
        from .add_ons import AsyncAddOns

        return AsyncAddOns(self._cfg, self._httpx_client)

    @functools.cached_property
    def adoption(self) -> AsyncAdoption:
        """The adoption API."""
        from .adoption import AsyncAdoption

        return AsyncAdoption(self._cfg, self._httpx_client)

    @functools.cached_property
    def ai(self) -> AsyncAi:
        """The ai API."""
        from .ai import AsyncAi

        return AsyncAi(self._cfg, self._httpx_client)

    @functools.cached_property
    def cancellation_flow(self) -> AsyncCancellationFlow:
        """The cancellation flow API."""
        from .cancellation_flow import AsyncCancellationFlow

        return AsyncCancellationFlow(self._cfg, self._httpx_client)

    @functools.cached_property
    def checkout_sessions(self) -> AsyncCheckoutSessions:
        """The checkout sessions API."""
        from .checkout_sessions import AsyncCheckoutSessions

        return AsyncCheckoutSessions(self._cfg, self._httpx_client)

    @functools.cached_property
    def connected_accounts(self) -> AsyncConnectedAccounts:
        """The connected accounts API."""
        from .connected_accounts import AsyncConnectedAccounts

        return AsyncConnectedAccounts(self._cfg, self._httpx_client)

    @functools.cached_property
    def coupons(self) -> AsyncCoupons:
        """The coupons API."""
        from .coupons import AsyncCoupons

        return AsyncCoupons(self._cfg, self._httpx_client)

    @functools.cached_property
    def credit_notes(self) -> AsyncCreditNotes:
        """The credit notes API."""
        from .credit_notes import AsyncCreditNotes

        return AsyncCreditNotes(self._cfg, self._httpx_client)

    @functools.cached_property
    def credit_units(self) -> AsyncCreditUnits:
        """The credit units API."""
        from .credit_units import AsyncCreditUnits

        return AsyncCreditUnits(self._cfg, self._httpx_client)

    @functools.cached_property
    def credits(self) -> AsyncCredits:
        """The credits API."""
        from .credits import AsyncCredits

        return AsyncCredits(self._cfg, self._httpx_client)

    @functools.cached_property
    def custom_property_definitions(self) -> AsyncCustomPropertyDefinitions:
        """The custom property definitions API."""
        from .custom_property_definitions import AsyncCustomPropertyDefinitions

        return AsyncCustomPropertyDefinitions(self._cfg, self._httpx_client)

    @functools.cached_property
    def customers(self) -> AsyncCustomers:
        """The customers API."""
        from .customers import AsyncCustomers

        return AsyncCustomers(self._cfg, self._httpx_client)

    @functools.cached_property
    def entitlements(self) -> AsyncEntitlements:
        """The entitlements API."""
        from .entitlements import AsyncEntitlements

        return AsyncEntitlements(self._cfg, self._httpx_client)

    @functools.cached_property
    def events(self) -> AsyncEvents:
        """The events API."""
        from .events import AsyncEvents

        return AsyncEvents(self._cfg, self._httpx_client)

    @functools.cached_property
    def feature_requests(self) -> AsyncFeatureRequests:
        """The feature requests API."""
        from .feature_requests import AsyncFeatureRequests

        return AsyncFeatureRequests(self._cfg, self._httpx_client)

    @functools.cached_property
    def features(self) -> AsyncFeatures:
        """The features API."""
        from .features import AsyncFeatures

        return AsyncFeatures(self._cfg, self._httpx_client)

    @functools.cached_property
    def invoices(self) -> AsyncInvoices:
        """The invoices API."""
        from .invoices import AsyncInvoices

        return AsyncInvoices(self._cfg, self._httpx_client)

    @functools.cached_property
    def invoicing_entities(self) -> AsyncInvoicingEntities:
        """The invoicing entities API."""
        from .invoicing_entities import AsyncInvoicingEntities

        return AsyncInvoicingEntities(self._cfg, self._httpx_client)

    @functools.cached_property
    def licenses(self) -> AsyncLicenses:
        """The licenses API."""
        from .licenses import AsyncLicenses

        return AsyncLicenses(self._cfg, self._httpx_client)

    @functools.cached_property
    def managed_quantities(self) -> AsyncManagedQuantities:
        """The managed quantities API."""
        from .managed_quantities import AsyncManagedQuantities

        return AsyncManagedQuantities(self._cfg, self._httpx_client)

    @functools.cached_property
    def me(self) -> AsyncMe:
        """The me API."""
        from .me import AsyncMe

        return AsyncMe(self._cfg, self._httpx_client)

    @functools.cached_property
    def metrics(self) -> AsyncMetrics:
        """The metrics API."""
        from .metrics import AsyncMetrics

        return AsyncMetrics(self._cfg, self._httpx_client)

    @functools.cached_property
    def oauth_apps(self) -> AsyncOauthApps:
        """The oauth apps API."""
        from .oauth_apps import AsyncOauthApps

        return AsyncOauthApps(self._cfg, self._httpx_client)

    @functools.cached_property
    def offers(self) -> AsyncOffers:
        """The offers API."""
        from .offers import AsyncOffers

        return AsyncOffers(self._cfg, self._httpx_client)

    @functools.cached_property
    def plans(self) -> AsyncPlans:
        """The plans API."""
        from .plans import AsyncPlans

        return AsyncPlans(self._cfg, self._httpx_client)

    @functools.cached_property
    def pricing_pages(self) -> AsyncPricingPages:
        """The pricing pages API."""
        from .pricing_pages import AsyncPricingPages

        return AsyncPricingPages(self._cfg, self._httpx_client)

    @functools.cached_property
    def product_families(self) -> AsyncProductFamilies:
        """The product families API."""
        from .product_families import AsyncProductFamilies

        return AsyncProductFamilies(self._cfg, self._httpx_client)

    @functools.cached_property
    def products(self) -> AsyncProducts:
        """The products API."""
        from .products import AsyncProducts

        return AsyncProducts(self._cfg, self._httpx_client)

    @functools.cached_property
    def quotes(self) -> AsyncQuotes:
        """The quotes API."""
        from .quotes import AsyncQuotes

        return AsyncQuotes(self._cfg, self._httpx_client)

    @functools.cached_property
    def rate_cards(self) -> AsyncRateCards:
        """The rate cards API."""
        from .rate_cards import AsyncRateCards

        return AsyncRateCards(self._cfg, self._httpx_client)

    @functools.cached_property
    def resource_types(self) -> AsyncResourceTypes:
        """The resource types API."""
        from .resource_types import AsyncResourceTypes

        return AsyncResourceTypes(self._cfg, self._httpx_client)

    @functools.cached_property
    def resources(self) -> AsyncResources:
        """The resources API."""
        from .resources import AsyncResources

        return AsyncResources(self._cfg, self._httpx_client)

    @functools.cached_property
    def rollouts(self) -> AsyncRollouts:
        """The rollouts API."""
        from .rollouts import AsyncRollouts

        return AsyncRollouts(self._cfg, self._httpx_client)

    @functools.cached_property
    def spend_limits(self) -> AsyncSpendLimits:
        """The spend limits API."""
        from .spend_limits import AsyncSpendLimits

        return AsyncSpendLimits(self._cfg, self._httpx_client)

    @functools.cached_property
    def subscriptions(self) -> AsyncSubscriptions:
        """The subscriptions API."""
        from .subscriptions import AsyncSubscriptions

        return AsyncSubscriptions(self._cfg, self._httpx_client)

    @functools.cached_property
    def tenant_api(self) -> AsyncTenantApi:
        """The tenant api API."""
        from .tenant_api import AsyncTenantApi

        return AsyncTenantApi(self._cfg, self._httpx_client)

    @functools.cached_property
    def usage(self) -> AsyncUsage:
        """The usage API."""
        from .usage import AsyncUsage

        return AsyncUsage(self._cfg, self._httpx_client)

    @functools.cached_property
    def webhooks(self) -> AsyncWebhooks:
        """The webhooks API."""
        from .webhooks import AsyncWebhooks

        return AsyncWebhooks(self._cfg, self._httpx_client)


class AsyncMeteroidWithRawResponse:
    """The resources of :class:`AsyncMeteroid`, whose methods return an :class:`APIResponse`."""

    def __init__(self, client: AsyncMeteroid) -> None:
        self._client = client

    @property
    def add_ons(self) -> AsyncAddOnsWithRawResponse:
        """The add ons API."""
        from .add_ons import AsyncAddOnsWithRawResponse

        return AsyncAddOnsWithRawResponse(self._client.add_ons)

    @property
    def adoption(self) -> AsyncAdoptionWithRawResponse:
        """The adoption API."""
        from .adoption import AsyncAdoptionWithRawResponse

        return AsyncAdoptionWithRawResponse(self._client.adoption)

    @property
    def ai(self) -> AsyncAiWithRawResponse:
        """The ai API."""
        from .ai import AsyncAiWithRawResponse

        return AsyncAiWithRawResponse(self._client.ai)

    @property
    def cancellation_flow(self) -> AsyncCancellationFlowWithRawResponse:
        """The cancellation flow API."""
        from .cancellation_flow import AsyncCancellationFlowWithRawResponse

        return AsyncCancellationFlowWithRawResponse(self._client.cancellation_flow)

    @property
    def checkout_sessions(self) -> AsyncCheckoutSessionsWithRawResponse:
        """The checkout sessions API."""
        from .checkout_sessions import AsyncCheckoutSessionsWithRawResponse

        return AsyncCheckoutSessionsWithRawResponse(self._client.checkout_sessions)

    @property
    def connected_accounts(self) -> AsyncConnectedAccountsWithRawResponse:
        """The connected accounts API."""
        from .connected_accounts import AsyncConnectedAccountsWithRawResponse

        return AsyncConnectedAccountsWithRawResponse(self._client.connected_accounts)

    @property
    def coupons(self) -> AsyncCouponsWithRawResponse:
        """The coupons API."""
        from .coupons import AsyncCouponsWithRawResponse

        return AsyncCouponsWithRawResponse(self._client.coupons)

    @property
    def credit_notes(self) -> AsyncCreditNotesWithRawResponse:
        """The credit notes API."""
        from .credit_notes import AsyncCreditNotesWithRawResponse

        return AsyncCreditNotesWithRawResponse(self._client.credit_notes)

    @property
    def credit_units(self) -> AsyncCreditUnitsWithRawResponse:
        """The credit units API."""
        from .credit_units import AsyncCreditUnitsWithRawResponse

        return AsyncCreditUnitsWithRawResponse(self._client.credit_units)

    @property
    def credits(self) -> AsyncCreditsWithRawResponse:
        """The credits API."""
        from .credits import AsyncCreditsWithRawResponse

        return AsyncCreditsWithRawResponse(self._client.credits)

    @property
    def custom_property_definitions(
        self,
    ) -> AsyncCustomPropertyDefinitionsWithRawResponse:
        """The custom property definitions API."""
        from .custom_property_definitions import (
            AsyncCustomPropertyDefinitionsWithRawResponse,
        )

        return AsyncCustomPropertyDefinitionsWithRawResponse(
            self._client.custom_property_definitions
        )

    @property
    def customers(self) -> AsyncCustomersWithRawResponse:
        """The customers API."""
        from .customers import AsyncCustomersWithRawResponse

        return AsyncCustomersWithRawResponse(self._client.customers)

    @property
    def entitlements(self) -> AsyncEntitlementsWithRawResponse:
        """The entitlements API."""
        from .entitlements import AsyncEntitlementsWithRawResponse

        return AsyncEntitlementsWithRawResponse(self._client.entitlements)

    @property
    def events(self) -> AsyncEventsWithRawResponse:
        """The events API."""
        from .events import AsyncEventsWithRawResponse

        return AsyncEventsWithRawResponse(self._client.events)

    @property
    def feature_requests(self) -> AsyncFeatureRequestsWithRawResponse:
        """The feature requests API."""
        from .feature_requests import AsyncFeatureRequestsWithRawResponse

        return AsyncFeatureRequestsWithRawResponse(self._client.feature_requests)

    @property
    def features(self) -> AsyncFeaturesWithRawResponse:
        """The features API."""
        from .features import AsyncFeaturesWithRawResponse

        return AsyncFeaturesWithRawResponse(self._client.features)

    @property
    def invoices(self) -> AsyncInvoicesWithRawResponse:
        """The invoices API."""
        from .invoices import AsyncInvoicesWithRawResponse

        return AsyncInvoicesWithRawResponse(self._client.invoices)

    @property
    def invoicing_entities(self) -> AsyncInvoicingEntitiesWithRawResponse:
        """The invoicing entities API."""
        from .invoicing_entities import AsyncInvoicingEntitiesWithRawResponse

        return AsyncInvoicingEntitiesWithRawResponse(self._client.invoicing_entities)

    @property
    def licenses(self) -> AsyncLicensesWithRawResponse:
        """The licenses API."""
        from .licenses import AsyncLicensesWithRawResponse

        return AsyncLicensesWithRawResponse(self._client.licenses)

    @property
    def managed_quantities(self) -> AsyncManagedQuantitiesWithRawResponse:
        """The managed quantities API."""
        from .managed_quantities import AsyncManagedQuantitiesWithRawResponse

        return AsyncManagedQuantitiesWithRawResponse(self._client.managed_quantities)

    @property
    def me(self) -> AsyncMeWithRawResponse:
        """The me API."""
        from .me import AsyncMeWithRawResponse

        return AsyncMeWithRawResponse(self._client.me)

    @property
    def metrics(self) -> AsyncMetricsWithRawResponse:
        """The metrics API."""
        from .metrics import AsyncMetricsWithRawResponse

        return AsyncMetricsWithRawResponse(self._client.metrics)

    @property
    def oauth_apps(self) -> AsyncOauthAppsWithRawResponse:
        """The oauth apps API."""
        from .oauth_apps import AsyncOauthAppsWithRawResponse

        return AsyncOauthAppsWithRawResponse(self._client.oauth_apps)

    @property
    def offers(self) -> AsyncOffersWithRawResponse:
        """The offers API."""
        from .offers import AsyncOffersWithRawResponse

        return AsyncOffersWithRawResponse(self._client.offers)

    @property
    def plans(self) -> AsyncPlansWithRawResponse:
        """The plans API."""
        from .plans import AsyncPlansWithRawResponse

        return AsyncPlansWithRawResponse(self._client.plans)

    @property
    def pricing_pages(self) -> AsyncPricingPagesWithRawResponse:
        """The pricing pages API."""
        from .pricing_pages import AsyncPricingPagesWithRawResponse

        return AsyncPricingPagesWithRawResponse(self._client.pricing_pages)

    @property
    def product_families(self) -> AsyncProductFamiliesWithRawResponse:
        """The product families API."""
        from .product_families import AsyncProductFamiliesWithRawResponse

        return AsyncProductFamiliesWithRawResponse(self._client.product_families)

    @property
    def products(self) -> AsyncProductsWithRawResponse:
        """The products API."""
        from .products import AsyncProductsWithRawResponse

        return AsyncProductsWithRawResponse(self._client.products)

    @property
    def quotes(self) -> AsyncQuotesWithRawResponse:
        """The quotes API."""
        from .quotes import AsyncQuotesWithRawResponse

        return AsyncQuotesWithRawResponse(self._client.quotes)

    @property
    def rate_cards(self) -> AsyncRateCardsWithRawResponse:
        """The rate cards API."""
        from .rate_cards import AsyncRateCardsWithRawResponse

        return AsyncRateCardsWithRawResponse(self._client.rate_cards)

    @property
    def resource_types(self) -> AsyncResourceTypesWithRawResponse:
        """The resource types API."""
        from .resource_types import AsyncResourceTypesWithRawResponse

        return AsyncResourceTypesWithRawResponse(self._client.resource_types)

    @property
    def resources(self) -> AsyncResourcesWithRawResponse:
        """The resources API."""
        from .resources import AsyncResourcesWithRawResponse

        return AsyncResourcesWithRawResponse(self._client.resources)

    @property
    def rollouts(self) -> AsyncRolloutsWithRawResponse:
        """The rollouts API."""
        from .rollouts import AsyncRolloutsWithRawResponse

        return AsyncRolloutsWithRawResponse(self._client.rollouts)

    @property
    def spend_limits(self) -> AsyncSpendLimitsWithRawResponse:
        """The spend limits API."""
        from .spend_limits import AsyncSpendLimitsWithRawResponse

        return AsyncSpendLimitsWithRawResponse(self._client.spend_limits)

    @property
    def subscriptions(self) -> AsyncSubscriptionsWithRawResponse:
        """The subscriptions API."""
        from .subscriptions import AsyncSubscriptionsWithRawResponse

        return AsyncSubscriptionsWithRawResponse(self._client.subscriptions)

    @property
    def tenant_api(self) -> AsyncTenantApiWithRawResponse:
        """The tenant api API."""
        from .tenant_api import AsyncTenantApiWithRawResponse

        return AsyncTenantApiWithRawResponse(self._client.tenant_api)

    @property
    def usage(self) -> AsyncUsageWithRawResponse:
        """The usage API."""
        from .usage import AsyncUsageWithRawResponse

        return AsyncUsageWithRawResponse(self._client.usage)

    @property
    def webhooks(self) -> AsyncWebhooksWithRawResponse:
        """The webhooks API."""
        from .webhooks import AsyncWebhooksWithRawResponse

        return AsyncWebhooksWithRawResponse(self._client.webhooks)
