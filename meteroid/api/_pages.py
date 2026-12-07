# this file is @generated
"""The pages of the list operations, each a subclass of the response model of its request."""

from __future__ import annotations

from ..models import (
    AddOn,
    AddOnList,
    AdoptionAccount,
    AdoptionAccountList,
    CheckoutSession,
    CheckoutSessionList,
    ConnectedAccount,
    ConnectedAccountList,
    Coupon,
    CouponList,
    CreditNote,
    CreditNoteList,
    CreditUnit,
    CreditUnitList,
    Customer,
    CustomerCreditGrant,
    CustomerCreditGrantList,
    CustomerList,
    CustomPropertyDefinition,
    CustomPropertyDefinitionList,
    Entitlement,
    EntitlementHistory,
    EntitlementOverrideList,
    Feature,
    FeatureList,
    FeatureRequest,
    FeatureRequestList,
    Invoice,
    InvoiceList,
    InvoicingEntity,
    InvoicingEntityList,
    LedgerEntry,
    LedgerEntryList,
    License,
    LicenseList,
    ManagedQuantity,
    ManagedQuantityList,
    Metric,
    MetricList,
    OAuthApp,
    OAuthAppList,
    Offer,
    OfferList,
    PaymentMethod,
    PaymentMethodList,
    Plan,
    PlanEntitlementList,
    PlanList,
    PlanVersionList,
    PlanVersionSummary,
    Product,
    ProductFamily,
    ProductFamilyList,
    ProductList,
    Quote,
    QuoteList,
    RateCardChange,
    RateCardChangeList,
    RateCardList,
    RateCardSummary,
    Resource,
    ResourceList,
    Rollout,
    RolloutList,
    RolloutSubscription,
    RolloutSubscriptionList,
    SpendLimit,
    SpendLimitList,
    SubscriptionList,
    SubscriptionSummary,
    UsageEvent,
    UsageEventList,
    WebhookDelivery,
    WebhookDeliveryList,
    WebhookEndpoint,
    WebhookEndpointList,
    WebhookEvent,
    WebhookEventList,
)
from ._pagination import AsyncPage, SyncPage

__all__ = [
    "AsyncAddOnsListPage",
    "AddOnsListPage",
    "AsyncAdoptionListAccountsPage",
    "AdoptionListAccountsPage",
    "AsyncCheckoutSessionsListPage",
    "CheckoutSessionsListPage",
    "AsyncConnectedAccountsListPage",
    "ConnectedAccountsListPage",
    "AsyncCouponsListPage",
    "CouponsListPage",
    "AsyncCreditNotesListPage",
    "CreditNotesListPage",
    "AsyncCreditUnitsListPage",
    "CreditUnitsListPage",
    "AsyncCreditsListLedgerPage",
    "CreditsListLedgerPage",
    "AsyncCreditsGrantsListPage",
    "CreditsGrantsListPage",
    "AsyncCustomPropertyDefinitionsListPage",
    "CustomPropertyDefinitionsListPage",
    "AsyncCustomersListPage",
    "CustomersListPage",
    "AsyncCustomersPaymentMethodsListPage",
    "CustomersPaymentMethodsListPage",
    "AsyncEntitlementsListHistoryPage",
    "EntitlementsListHistoryPage",
    "AsyncEntitlementsOverridesListPage",
    "EntitlementsOverridesListPage",
    "AsyncFeatureRequestsListPage",
    "FeatureRequestsListPage",
    "AsyncFeaturesListPage",
    "FeaturesListPage",
    "AsyncInvoicesListPage",
    "InvoicesListPage",
    "AsyncInvoicingEntitiesListPage",
    "InvoicingEntitiesListPage",
    "AsyncLicensesListPage",
    "LicensesListPage",
    "AsyncManagedQuantitiesListPage",
    "ManagedQuantitiesListPage",
    "AsyncMetricsListPage",
    "MetricsListPage",
    "AsyncOauthAppsListPage",
    "OauthAppsListPage",
    "AsyncOffersListPage",
    "OffersListPage",
    "AsyncPlansListPage",
    "PlansListPage",
    "AsyncPlansListVersionsPage",
    "PlansListVersionsPage",
    "AsyncPlansEntitlementsListPage",
    "PlansEntitlementsListPage",
    "AsyncProductFamiliesListPage",
    "ProductFamiliesListPage",
    "AsyncProductsListPage",
    "ProductsListPage",
    "AsyncQuotesListPage",
    "QuotesListPage",
    "AsyncRateCardsListPage",
    "RateCardsListPage",
    "AsyncRateCardsListChangesPage",
    "RateCardsListChangesPage",
    "AsyncResourcesListPage",
    "ResourcesListPage",
    "AsyncRolloutsListPage",
    "RolloutsListPage",
    "AsyncRolloutsListSubscriptionsPage",
    "RolloutsListSubscriptionsPage",
    "AsyncSpendLimitsListPage",
    "SpendLimitsListPage",
    "AsyncSubscriptionsListPage",
    "SubscriptionsListPage",
    "AsyncUsageEventsListForCustomerPage",
    "UsageEventsListForCustomerPage",
    "AsyncUsageEventsListForSubscriptionPage",
    "UsageEventsListForSubscriptionPage",
    "AsyncWebhooksEndpointsListPage",
    "WebhooksEndpointsListPage",
    "AsyncWebhooksEndpointsListDeliveriesPage",
    "WebhooksEndpointsListDeliveriesPage",
    "AsyncWebhooksEventsListPage",
    "WebhooksEventsListPage",
]


class AddOnsListPage(SyncPage[AddOn, AddOnList], AddOnList):
    """A page of :class:`AddOn`, and the :class:`AddOnList` response of its request."""


class AsyncAddOnsListPage(AsyncPage[AddOn, AddOnList], AddOnList):
    """A page of :class:`AddOn`, and the :class:`AddOnList` response of its request."""


class AdoptionListAccountsPage(
    SyncPage[AdoptionAccount, AdoptionAccountList], AdoptionAccountList
):
    """A page of :class:`AdoptionAccount`, and the :class:`AdoptionAccountList` response of its request."""


class AsyncAdoptionListAccountsPage(
    AsyncPage[AdoptionAccount, AdoptionAccountList], AdoptionAccountList
):
    """A page of :class:`AdoptionAccount`, and the :class:`AdoptionAccountList` response of its request."""


class CheckoutSessionsListPage(
    SyncPage[CheckoutSession, CheckoutSessionList], CheckoutSessionList
):
    """A page of :class:`CheckoutSession`, and the :class:`CheckoutSessionList` response of its request."""


class AsyncCheckoutSessionsListPage(
    AsyncPage[CheckoutSession, CheckoutSessionList], CheckoutSessionList
):
    """A page of :class:`CheckoutSession`, and the :class:`CheckoutSessionList` response of its request."""


class ConnectedAccountsListPage(
    SyncPage[ConnectedAccount, ConnectedAccountList], ConnectedAccountList
):
    """A page of :class:`ConnectedAccount`, and the :class:`ConnectedAccountList` response of its request."""


class AsyncConnectedAccountsListPage(
    AsyncPage[ConnectedAccount, ConnectedAccountList], ConnectedAccountList
):
    """A page of :class:`ConnectedAccount`, and the :class:`ConnectedAccountList` response of its request."""


class CouponsListPage(SyncPage[Coupon, CouponList], CouponList):
    """A page of :class:`Coupon`, and the :class:`CouponList` response of its request."""


class AsyncCouponsListPage(AsyncPage[Coupon, CouponList], CouponList):
    """A page of :class:`Coupon`, and the :class:`CouponList` response of its request."""


class CreditNotesListPage(SyncPage[CreditNote, CreditNoteList], CreditNoteList):
    """A page of :class:`CreditNote`, and the :class:`CreditNoteList` response of its request."""


class AsyncCreditNotesListPage(AsyncPage[CreditNote, CreditNoteList], CreditNoteList):
    """A page of :class:`CreditNote`, and the :class:`CreditNoteList` response of its request."""


class CreditUnitsListPage(SyncPage[CreditUnit, CreditUnitList], CreditUnitList):
    """A page of :class:`CreditUnit`, and the :class:`CreditUnitList` response of its request."""


class AsyncCreditUnitsListPage(AsyncPage[CreditUnit, CreditUnitList], CreditUnitList):
    """A page of :class:`CreditUnit`, and the :class:`CreditUnitList` response of its request."""


class CreditsListLedgerPage(SyncPage[LedgerEntry, LedgerEntryList], LedgerEntryList):
    """A page of :class:`LedgerEntry`, and the :class:`LedgerEntryList` response of its request."""


class AsyncCreditsListLedgerPage(
    AsyncPage[LedgerEntry, LedgerEntryList], LedgerEntryList
):
    """A page of :class:`LedgerEntry`, and the :class:`LedgerEntryList` response of its request."""


class CreditsGrantsListPage(
    SyncPage[CustomerCreditGrant, CustomerCreditGrantList], CustomerCreditGrantList
):
    """A page of :class:`CustomerCreditGrant`, and the :class:`CustomerCreditGrantList` response of its request."""


class AsyncCreditsGrantsListPage(
    AsyncPage[CustomerCreditGrant, CustomerCreditGrantList], CustomerCreditGrantList
):
    """A page of :class:`CustomerCreditGrant`, and the :class:`CustomerCreditGrantList` response of its request."""


class CustomPropertyDefinitionsListPage(
    SyncPage[CustomPropertyDefinition, CustomPropertyDefinitionList],
    CustomPropertyDefinitionList,
):
    """A page of :class:`CustomPropertyDefinition`, and the :class:`CustomPropertyDefinitionList` response of its request."""


class AsyncCustomPropertyDefinitionsListPage(
    AsyncPage[CustomPropertyDefinition, CustomPropertyDefinitionList],
    CustomPropertyDefinitionList,
):
    """A page of :class:`CustomPropertyDefinition`, and the :class:`CustomPropertyDefinitionList` response of its request."""


class CustomersListPage(SyncPage[Customer, CustomerList], CustomerList):
    """A page of :class:`Customer`, and the :class:`CustomerList` response of its request."""


class AsyncCustomersListPage(AsyncPage[Customer, CustomerList], CustomerList):
    """A page of :class:`Customer`, and the :class:`CustomerList` response of its request."""


class CustomersPaymentMethodsListPage(
    SyncPage[PaymentMethod, PaymentMethodList], PaymentMethodList
):
    """A page of :class:`PaymentMethod`, and the :class:`PaymentMethodList` response of its request."""


class AsyncCustomersPaymentMethodsListPage(
    AsyncPage[PaymentMethod, PaymentMethodList], PaymentMethodList
):
    """A page of :class:`PaymentMethod`, and the :class:`PaymentMethodList` response of its request."""


class EntitlementsListHistoryPage(
    SyncPage[Entitlement, EntitlementHistory], EntitlementHistory
):
    """A page of :class:`Entitlement`, and the :class:`EntitlementHistory` response of its request."""


class AsyncEntitlementsListHistoryPage(
    AsyncPage[Entitlement, EntitlementHistory], EntitlementHistory
):
    """A page of :class:`Entitlement`, and the :class:`EntitlementHistory` response of its request."""


class EntitlementsOverridesListPage(
    SyncPage[Entitlement, EntitlementOverrideList], EntitlementOverrideList
):
    """A page of :class:`Entitlement`, and the :class:`EntitlementOverrideList` response of its request."""


class AsyncEntitlementsOverridesListPage(
    AsyncPage[Entitlement, EntitlementOverrideList], EntitlementOverrideList
):
    """A page of :class:`Entitlement`, and the :class:`EntitlementOverrideList` response of its request."""


class FeatureRequestsListPage(
    SyncPage[FeatureRequest, FeatureRequestList], FeatureRequestList
):
    """A page of :class:`FeatureRequest`, and the :class:`FeatureRequestList` response of its request."""


class AsyncFeatureRequestsListPage(
    AsyncPage[FeatureRequest, FeatureRequestList], FeatureRequestList
):
    """A page of :class:`FeatureRequest`, and the :class:`FeatureRequestList` response of its request."""


class FeaturesListPage(SyncPage[Feature, FeatureList], FeatureList):
    """A page of :class:`Feature`, and the :class:`FeatureList` response of its request."""


class AsyncFeaturesListPage(AsyncPage[Feature, FeatureList], FeatureList):
    """A page of :class:`Feature`, and the :class:`FeatureList` response of its request."""


class InvoicesListPage(SyncPage[Invoice, InvoiceList], InvoiceList):
    """A page of :class:`Invoice`, and the :class:`InvoiceList` response of its request."""


class AsyncInvoicesListPage(AsyncPage[Invoice, InvoiceList], InvoiceList):
    """A page of :class:`Invoice`, and the :class:`InvoiceList` response of its request."""


class InvoicingEntitiesListPage(
    SyncPage[InvoicingEntity, InvoicingEntityList], InvoicingEntityList
):
    """A page of :class:`InvoicingEntity`, and the :class:`InvoicingEntityList` response of its request."""


class AsyncInvoicingEntitiesListPage(
    AsyncPage[InvoicingEntity, InvoicingEntityList], InvoicingEntityList
):
    """A page of :class:`InvoicingEntity`, and the :class:`InvoicingEntityList` response of its request."""


class LicensesListPage(SyncPage[License, LicenseList], LicenseList):
    """A page of :class:`License`, and the :class:`LicenseList` response of its request."""


class AsyncLicensesListPage(AsyncPage[License, LicenseList], LicenseList):
    """A page of :class:`License`, and the :class:`LicenseList` response of its request."""


class ManagedQuantitiesListPage(
    SyncPage[ManagedQuantity, ManagedQuantityList], ManagedQuantityList
):
    """A page of :class:`ManagedQuantity`, and the :class:`ManagedQuantityList` response of its request."""


class AsyncManagedQuantitiesListPage(
    AsyncPage[ManagedQuantity, ManagedQuantityList], ManagedQuantityList
):
    """A page of :class:`ManagedQuantity`, and the :class:`ManagedQuantityList` response of its request."""


class MetricsListPage(SyncPage[Metric, MetricList], MetricList):
    """A page of :class:`Metric`, and the :class:`MetricList` response of its request."""


class AsyncMetricsListPage(AsyncPage[Metric, MetricList], MetricList):
    """A page of :class:`Metric`, and the :class:`MetricList` response of its request."""


class OauthAppsListPage(SyncPage[OAuthApp, OAuthAppList], OAuthAppList):
    """A page of :class:`OAuthApp`, and the :class:`OAuthAppList` response of its request."""


class AsyncOauthAppsListPage(AsyncPage[OAuthApp, OAuthAppList], OAuthAppList):
    """A page of :class:`OAuthApp`, and the :class:`OAuthAppList` response of its request."""


class OffersListPage(SyncPage[Offer, OfferList], OfferList):
    """A page of :class:`Offer`, and the :class:`OfferList` response of its request."""


class AsyncOffersListPage(AsyncPage[Offer, OfferList], OfferList):
    """A page of :class:`Offer`, and the :class:`OfferList` response of its request."""


class PlansListPage(SyncPage[Plan, PlanList], PlanList):
    """A page of :class:`Plan`, and the :class:`PlanList` response of its request."""


class AsyncPlansListPage(AsyncPage[Plan, PlanList], PlanList):
    """A page of :class:`Plan`, and the :class:`PlanList` response of its request."""


class PlansListVersionsPage(
    SyncPage[PlanVersionSummary, PlanVersionList], PlanVersionList
):
    """A page of :class:`PlanVersionSummary`, and the :class:`PlanVersionList` response of its request."""


class AsyncPlansListVersionsPage(
    AsyncPage[PlanVersionSummary, PlanVersionList], PlanVersionList
):
    """A page of :class:`PlanVersionSummary`, and the :class:`PlanVersionList` response of its request."""


class PlansEntitlementsListPage(
    SyncPage[Entitlement, PlanEntitlementList], PlanEntitlementList
):
    """A page of :class:`Entitlement`, and the :class:`PlanEntitlementList` response of its request."""


class AsyncPlansEntitlementsListPage(
    AsyncPage[Entitlement, PlanEntitlementList], PlanEntitlementList
):
    """A page of :class:`Entitlement`, and the :class:`PlanEntitlementList` response of its request."""


class ProductFamiliesListPage(
    SyncPage[ProductFamily, ProductFamilyList], ProductFamilyList
):
    """A page of :class:`ProductFamily`, and the :class:`ProductFamilyList` response of its request."""


class AsyncProductFamiliesListPage(
    AsyncPage[ProductFamily, ProductFamilyList], ProductFamilyList
):
    """A page of :class:`ProductFamily`, and the :class:`ProductFamilyList` response of its request."""


class ProductsListPage(SyncPage[Product, ProductList], ProductList):
    """A page of :class:`Product`, and the :class:`ProductList` response of its request."""


class AsyncProductsListPage(AsyncPage[Product, ProductList], ProductList):
    """A page of :class:`Product`, and the :class:`ProductList` response of its request."""


class QuotesListPage(SyncPage[Quote, QuoteList], QuoteList):
    """A page of :class:`Quote`, and the :class:`QuoteList` response of its request."""


class AsyncQuotesListPage(AsyncPage[Quote, QuoteList], QuoteList):
    """A page of :class:`Quote`, and the :class:`QuoteList` response of its request."""


class RateCardsListPage(SyncPage[RateCardSummary, RateCardList], RateCardList):
    """A page of :class:`RateCardSummary`, and the :class:`RateCardList` response of its request."""


class AsyncRateCardsListPage(AsyncPage[RateCardSummary, RateCardList], RateCardList):
    """A page of :class:`RateCardSummary`, and the :class:`RateCardList` response of its request."""


class RateCardsListChangesPage(
    SyncPage[RateCardChange, RateCardChangeList], RateCardChangeList
):
    """A page of :class:`RateCardChange`, and the :class:`RateCardChangeList` response of its request."""


class AsyncRateCardsListChangesPage(
    AsyncPage[RateCardChange, RateCardChangeList], RateCardChangeList
):
    """A page of :class:`RateCardChange`, and the :class:`RateCardChangeList` response of its request."""


class ResourcesListPage(SyncPage[Resource, ResourceList], ResourceList):
    """A page of :class:`Resource`, and the :class:`ResourceList` response of its request."""


class AsyncResourcesListPage(AsyncPage[Resource, ResourceList], ResourceList):
    """A page of :class:`Resource`, and the :class:`ResourceList` response of its request."""


class RolloutsListPage(SyncPage[Rollout, RolloutList], RolloutList):
    """A page of :class:`Rollout`, and the :class:`RolloutList` response of its request."""


class AsyncRolloutsListPage(AsyncPage[Rollout, RolloutList], RolloutList):
    """A page of :class:`Rollout`, and the :class:`RolloutList` response of its request."""


class RolloutsListSubscriptionsPage(
    SyncPage[RolloutSubscription, RolloutSubscriptionList], RolloutSubscriptionList
):
    """A page of :class:`RolloutSubscription`, and the :class:`RolloutSubscriptionList` response of its request."""


class AsyncRolloutsListSubscriptionsPage(
    AsyncPage[RolloutSubscription, RolloutSubscriptionList], RolloutSubscriptionList
):
    """A page of :class:`RolloutSubscription`, and the :class:`RolloutSubscriptionList` response of its request."""


class SpendLimitsListPage(SyncPage[SpendLimit, SpendLimitList], SpendLimitList):
    """A page of :class:`SpendLimit`, and the :class:`SpendLimitList` response of its request."""


class AsyncSpendLimitsListPage(AsyncPage[SpendLimit, SpendLimitList], SpendLimitList):
    """A page of :class:`SpendLimit`, and the :class:`SpendLimitList` response of its request."""


class SubscriptionsListPage(
    SyncPage[SubscriptionSummary, SubscriptionList], SubscriptionList
):
    """A page of :class:`SubscriptionSummary`, and the :class:`SubscriptionList` response of its request."""


class AsyncSubscriptionsListPage(
    AsyncPage[SubscriptionSummary, SubscriptionList], SubscriptionList
):
    """A page of :class:`SubscriptionSummary`, and the :class:`SubscriptionList` response of its request."""


class UsageEventsListForCustomerPage(
    SyncPage[UsageEvent, UsageEventList], UsageEventList
):
    """A page of :class:`UsageEvent`, and the :class:`UsageEventList` response of its request."""


class AsyncUsageEventsListForCustomerPage(
    AsyncPage[UsageEvent, UsageEventList], UsageEventList
):
    """A page of :class:`UsageEvent`, and the :class:`UsageEventList` response of its request."""


class UsageEventsListForSubscriptionPage(
    SyncPage[UsageEvent, UsageEventList], UsageEventList
):
    """A page of :class:`UsageEvent`, and the :class:`UsageEventList` response of its request."""


class AsyncUsageEventsListForSubscriptionPage(
    AsyncPage[UsageEvent, UsageEventList], UsageEventList
):
    """A page of :class:`UsageEvent`, and the :class:`UsageEventList` response of its request."""


class WebhooksEndpointsListPage(
    SyncPage[WebhookEndpoint, WebhookEndpointList], WebhookEndpointList
):
    """A page of :class:`WebhookEndpoint`, and the :class:`WebhookEndpointList` response of its request."""


class AsyncWebhooksEndpointsListPage(
    AsyncPage[WebhookEndpoint, WebhookEndpointList], WebhookEndpointList
):
    """A page of :class:`WebhookEndpoint`, and the :class:`WebhookEndpointList` response of its request."""


class WebhooksEndpointsListDeliveriesPage(
    SyncPage[WebhookDelivery, WebhookDeliveryList], WebhookDeliveryList
):
    """A page of :class:`WebhookDelivery`, and the :class:`WebhookDeliveryList` response of its request."""


class AsyncWebhooksEndpointsListDeliveriesPage(
    AsyncPage[WebhookDelivery, WebhookDeliveryList], WebhookDeliveryList
):
    """A page of :class:`WebhookDelivery`, and the :class:`WebhookDeliveryList` response of its request."""


class WebhooksEventsListPage(
    SyncPage[WebhookEvent, WebhookEventList], WebhookEventList
):
    """A page of :class:`WebhookEvent`, and the :class:`WebhookEventList` response of its request."""


class AsyncWebhooksEventsListPage(
    AsyncPage[WebhookEvent, WebhookEventList], WebhookEventList
):
    """A page of :class:`WebhookEvent`, and the :class:`WebhookEventList` response of its request."""
