# this file is @generated
"""Models for the Meteroid API.

Each model's module is imported the first time the model is used.
"""

from __future__ import annotations

# Importing a submodule (`list.py`, `t.py`) binds its name here, so this module's own names
# are kept clear of them.
import builtins as _builtins
import importlib as _importlib
import typing as _t

from ..serialization import UNSET, UnknownVariant, Unset

if _t.TYPE_CHECKING:
    from .actor import Actor
    from .actor_type import ActorType, ActorTypeLiteral
    from .add_on import AddOn
    from .add_on_event import AddOnEvent
    from .add_on_event_data import AddOnEventData
    from .add_on_id import AddOnId
    from .add_on_list_response import AddOnListResponse
    from .address import Address, AddressParam
    from .alert_id import AlertId
    from .alert_triggered_event_data import AlertTriggeredEventData
    from .alert_triggered_webhook_event import AlertTriggeredWebhookEvent
    from .all_components_scope import AllComponentsScope, AllComponentsScopeParam
    from .amend_event_request import AmendEventRequest, AmendEventRequestParam
    from .app_count_explain import AppCountExplain
    from .app_counted_effective_entitlement_value import (
        AppCountedEffectiveEntitlementValue,
    )
    from .applied_coupon import AppliedCoupon
    from .applied_coupon_detailed import AppliedCouponDetailed
    from .applied_coupon_id import AppliedCouponId
    from .attributed_to import AttributedTo, AttributedToParam
    from .attributed_to_customer_variant import (
        AttributedToCustomerVariant,
        AttributedToCustomerVariantParam,
    )
    from .attributed_to_type_variant import (
        AttributedToTypeVariant,
        AttributedToTypeVariantParam,
    )
    from .auto_top_up import AutoTopUp
    from .auto_top_up_cap_reached_event import AutoTopUpCapReachedEvent
    from .auto_top_up_cap_reached_event_data import AutoTopUpCapReachedEventData
    from .auto_top_up_consent_changed_event import AutoTopUpConsentChangedEvent
    from .auto_top_up_consent_changed_event_data import AutoTopUpConsentChangedEventData
    from .auto_top_up_event import AutoTopUpEvent
    from .auto_top_up_event_data import AutoTopUpEventData
    from .auto_top_up_method import AutoTopUpMethod, AutoTopUpMethodLiteral
    from .auto_top_up_status import AutoTopUpStatus, AutoTopUpStatusLiteral
    from .auto_top_up_write_request import (
        AutoTopUpWriteRequest,
        AutoTopUpWriteRequestParam,
    )
    from .available_parameters import AvailableParameters
    from .bank_account_id import BankAccountId
    from .bank_transfer_payment_method_config import (
        BankTransferPaymentMethodConfig,
        BankTransferPaymentMethodConfigParam,
    )
    from .batch_job_chunk_id import BatchJobChunkId
    from .batch_job_detail_response import BatchJobDetailResponse
    from .batch_job_failures_response import BatchJobFailuresResponse
    from .batch_job_id import BatchJobId
    from .batch_job_item_failure_response import BatchJobItemFailureResponse
    from .batch_job_list_response import BatchJobListResponse
    from .batch_job_response import BatchJobResponse
    from .batch_job_status import BatchJobStatus, BatchJobStatusLiteral
    from .batch_job_type import BatchJobType, BatchJobTypeLiteral
    from .billable_metric_id import BillableMetricId
    from .billing_config import BillingConfig, BillingConfigParam
    from .billing_cycle_reset_period import (
        BillingCycleResetPeriod,
        BillingCycleResetPeriodParam,
    )
    from .billing_metric_aggregate_enum import (
        BillingMetricAggregateEnum,
        BillingMetricAggregateEnumLiteral,
    )
    from .billing_period_enum import BillingPeriodEnum, BillingPeriodEnumLiteral
    from .billing_type import BillingType, BillingTypeLiteral
    from .billing_type_enum import BillingTypeEnum, BillingTypeEnumLiteral
    from .boolean_config_value import BooleanConfigValue, BooleanConfigValueParam
    from .boolean_effective_entitlement_value import BooleanEffectiveEntitlementValue
    from .boolean_entitlement_value import (
        BooleanEntitlementValue,
        BooleanEntitlementValueParam,
    )
    from .boolean_feature_type import BooleanFeatureType, BooleanFeatureTypeParam
    from .boolean_resolved_entitlement_value import BooleanResolvedEntitlementValue
    from .calendar_reset_period import CalendarResetPeriod, CalendarResetPeriodParam
    from .calendar_unit import CalendarUnit, CalendarUnitLiteral
    from .cancel_checkout_session_response import CancelCheckoutSessionResponse
    from .cancel_subscription_request import (
        CancelSubscriptionRequest,
        CancelSubscriptionRequestParam,
    )
    from .cancel_subscription_response import CancelSubscriptionResponse
    from .capacity_fee import CapacityFee
    from .capacity_fee_structure import CapacityFeeStructure, CapacityFeeStructureParam
    from .capacity_plan_fee import CapacityPlanFee, CapacityPlanFeeParam
    from .capacity_pricing import CapacityPricing, CapacityPricingParam
    from .capacity_threshold import CapacityThreshold, CapacityThresholdParam
    from .checkout_payment_kept_as_credit_event import CheckoutPaymentKeptAsCreditEvent
    from .checkout_payment_kept_as_credit_event_data import (
        CheckoutPaymentKeptAsCreditEventData,
    )
    from .checkout_session import CheckoutSession
    from .checkout_session_id import CheckoutSessionId
    from .checkout_session_status import (
        CheckoutSessionStatus,
        CheckoutSessionStatusLiteral,
    )
    from .checkout_type import CheckoutType, CheckoutTypeLiteral
    from .component_override import ComponentOverride, ComponentOverrideParam
    from .component_parameterization import (
        ComponentParameterization,
        ComponentParameterizationParam,
    )
    from .component_parameters import ComponentParameters, ComponentParametersParam
    from .components_scope import ComponentsScope, ComponentsScopeParam
    from .config_effective_entitlement_value import ConfigEffectiveEntitlementValue
    from .config_entitlement_value import (
        ConfigEntitlementValue,
        ConfigEntitlementValueParam,
    )
    from .config_feature_type import ConfigFeatureType, ConfigFeatureTypeParam
    from .config_resolved_entitlement_value import ConfigResolvedEntitlementValue
    from .config_value import ConfigValue, ConfigValueParam
    from .config_value_type import ConfigValueType, ConfigValueTypeLiteral
    from .connected_account import ConnectedAccount
    from .connected_account_id import ConnectedAccountId
    from .connected_accounts_response import ConnectedAccountsResponse
    from .connection_status import ConnectionStatus, ConnectionStatusLiteral
    from .connection_type import ConnectionType, ConnectionTypeLiteral
    from .country_code import CountryCode
    from .coupon import Coupon
    from .coupon_credit_scope import CouponCreditScope, CouponCreditScopeLiteral
    from .coupon_discount import CouponDiscount, CouponDiscountParam
    from .coupon_event import CouponEvent
    from .coupon_event_data import CouponEventData
    from .coupon_filter import CouponFilter, CouponFilterLiteral
    from .coupon_id import CouponId
    from .coupon_line_item import CouponLineItem
    from .coupon_list_response import CouponListResponse
    from .create_add_on_request import CreateAddOnRequest, CreateAddOnRequestParam
    from .create_checkout_session_request import (
        CreateCheckoutSessionRequest,
        CreateCheckoutSessionRequestParam,
    )
    from .create_checkout_session_response import CreateCheckoutSessionResponse
    from .create_connected_account_request import (
        CreateConnectedAccountRequest,
        CreateConnectedAccountRequestParam,
    )
    from .create_connected_account_response import CreateConnectedAccountResponse
    from .create_coupon_request import CreateCouponRequest, CreateCouponRequestParam
    from .create_credit_grant_request import (
        CreateCreditGrantRequest,
        CreateCreditGrantRequestParam,
    )
    from .create_entitlements_request import (
        CreateEntitlementsRequest,
        CreateEntitlementsRequestParam,
    )
    from .create_feature_request import CreateFeatureRequest, CreateFeatureRequestParam
    from .create_metric_request import CreateMetricRequest, CreateMetricRequestParam
    from .create_o_auth_app_request import (
        CreateOAuthAppRequest,
        CreateOAuthAppRequestParam,
    )
    from .create_onboarding_link_request import (
        CreateOnboardingLinkRequest,
        CreateOnboardingLinkRequestParam,
    )
    from .create_plan_request import CreatePlanRequest, CreatePlanRequestParam
    from .create_product_request import CreateProductRequest, CreateProductRequestParam
    from .create_subscription_add_on import (
        CreateSubscriptionAddOn,
        CreateSubscriptionAddOnParam,
    )
    from .create_subscription_components import (
        CreateSubscriptionComponents,
        CreateSubscriptionComponentsParam,
    )
    from .create_top_up_request import CreateTopUpRequest, CreateTopUpRequestParam
    from .create_webhook_endpoint_request import (
        CreateWebhookEndpointRequest,
        CreateWebhookEndpointRequestParam,
    )
    from .created_webhook_endpoint import CreatedWebhookEndpoint
    from .credit_applies_to import CreditAppliesTo, CreditAppliesToLiteral
    from .credit_balance_effective_entitlement_value import (
        CreditBalanceEffectiveEntitlementValue,
    )
    from .credit_balance_explain import CreditBalanceExplain
    from .credit_cap import CreditCap, CreditCapParam
    from .credit_caps import CreditCaps, CreditCapsParam
    from .credit_cost import CreditCost
    from .credit_cost_request import CreditCostRequest, CreditCostRequestParam
    from .credit_discount import CreditDiscount, CreditDiscountParam
    from .credit_exhausted_rule import CreditExhaustedRule, CreditExhaustedRuleParam
    from .credit_exhausted_rule_invoice import (
        CreditExhaustedRuleInvoice,
        CreditExhaustedRuleInvoiceParam,
    )
    from .credit_exhausted_rule_pause import (
        CreditExhaustedRulePause,
        CreditExhaustedRulePauseParam,
    )
    from .credit_expiry_unit import CreditExpiryUnit, CreditExpiryUnitLiteral
    from .credit_fee import CreditFee
    from .credit_fee_structure import CreditFeeStructure, CreditFeeStructureParam
    from .credit_grant import CreditGrant
    from .credit_grant_expired_event import CreditGrantExpiredEvent
    from .credit_grant_expired_event_data import CreditGrantExpiredEventData
    from .credit_grant_id import CreditGrantId
    from .credit_grant_kind import CreditGrantKind, CreditGrantKindLiteral
    from .credit_grant_lapse_reason import (
        CreditGrantLapseReason,
        CreditGrantLapseReasonLiteral,
    )
    from .credit_grant_list_response import CreditGrantListResponse
    from .credit_grant_source import CreditGrantSource, CreditGrantSourceLiteral
    from .credit_grant_status import CreditGrantStatus, CreditGrantStatusLiteral
    from .credit_grant_type import CreditGrantType, CreditGrantTypeLiteral
    from .credit_grant_updated_event import CreditGrantUpdatedEvent
    from .credit_grant_updated_event_data import CreditGrantUpdatedEventData
    from .credit_note import CreditNote
    from .credit_note_custom_properties_request import (
        CreditNoteCustomPropertiesRequest,
        CreditNoteCustomPropertiesRequestParam,
    )
    from .credit_note_event import CreditNoteEvent
    from .credit_note_event_data import CreditNoteEventData
    from .credit_note_id import CreditNoteId
    from .credit_note_list_response import CreditNoteListResponse
    from .credit_note_status import CreditNoteStatus, CreditNoteStatusLiteral
    from .credit_pack_expiry import CreditPackExpiry, CreditPackExpiryParam
    from .credit_pack_rollover import CreditPackRollover, CreditPackRolloverParam
    from .credit_pack_unit import CreditPackUnit
    from .credit_plan_fee import CreditPlanFee, CreditPlanFeeParam
    from .credit_type import CreditType, CreditTypeLiteral
    from .credit_unit import CreditUnit
    from .credit_unit_create_request import (
        CreditUnitCreateRequest,
        CreditUnitCreateRequestParam,
    )
    from .credit_unit_list_response import CreditUnitListResponse
    from .credit_unit_price import CreditUnitPrice
    from .credit_unit_price_list_response import CreditUnitPriceListResponse
    from .credit_unit_price_set_request import (
        CreditUnitPriceSetRequest,
        CreditUnitPriceSetRequestParam,
    )
    from .credit_unit_update_request import (
        CreditUnitUpdateRequest,
        CreditUnitUpdateRequestParam,
    )
    from .currency import Currency, CurrencyLiteral
    from .custom_property_definition import CustomPropertyDefinition
    from .custom_property_definition_create_request import (
        CustomPropertyDefinitionCreateRequest,
        CustomPropertyDefinitionCreateRequestParam,
    )
    from .custom_property_definition_id import CustomPropertyDefinitionId
    from .custom_property_definition_list_response import (
        CustomPropertyDefinitionListResponse,
    )
    from .custom_property_definition_update_request import (
        CustomPropertyDefinitionUpdateRequest,
        CustomPropertyDefinitionUpdateRequestParam,
    )
    from .custom_property_entity_type import (
        CustomPropertyEntityType,
        CustomPropertyEntityTypeLiteral,
    )
    from .custom_property_type import CustomPropertyType, CustomPropertyTypeLiteral
    from .custom_tax_rate import CustomTaxRate, CustomTaxRateParam
    from .customer import Customer
    from .customer_create_request import (
        CustomerCreateRequest,
        CustomerCreateRequestParam,
    )
    from .customer_details import CustomerDetails
    from .customer_event import CustomerEvent
    from .customer_event_data import CustomerEventData
    from .customer_id import CustomerId
    from .customer_list_response import CustomerListResponse
    from .customer_patch_request import CustomerPatchRequest, CustomerPatchRequestParam
    from .customer_payment_method_id import CustomerPaymentMethodId
    from .customer_portal_scope import CustomerPortalScope, CustomerPortalScopeLiteral
    from .customer_portal_token_request import (
        CustomerPortalTokenRequest,
        CustomerPortalTokenRequestParam,
    )
    from .customer_portal_token_response import CustomerPortalTokenResponse
    from .customer_signal_event_data import CustomerSignalEventData
    from .customer_signal_webhook_event import CustomerSignalWebhookEvent
    from .customer_type import CustomerType, CustomerTypeLiteral
    from .customer_update_request import (
        CustomerUpdateRequest,
        CustomerUpdateRequestParam,
    )
    from .deciding_candidate import DecidingCandidate
    from .decline_kind import DeclineKind, DeclineKindLiteral
    from .dimension_rate import DimensionRate, DimensionRateParam
    from .dimension_rates_plan_pricing import (
        DimensionRatesPlanPricing,
        DimensionRatesPlanPricingParam,
    )
    from .discard_reason import DiscardReason, DiscardReasonLiteral
    from .double_segmentation_matrix import (
        DoubleSegmentationMatrix,
        DoubleSegmentationMatrixParam,
    )
    from .e_invoicing_finding import EInvoicingFinding
    from .e_invoicing_status import EInvoicingStatus, EInvoicingStatusLiteral
    from .effective_entitlement import EffectiveEntitlement
    from .effective_entitlement_list_response import EffectiveEntitlementListResponse
    from .effective_entitlement_value import EffectiveEntitlementValue
    from .electronic_address import ElectronicAddress, ElectronicAddressParam
    from .entitlement import Entitlement
    from .entitlement_check import EntitlementCheck
    from .entitlement_check_feature import EntitlementCheckFeature
    from .entitlement_check_limit import EntitlementCheckLimit
    from .entitlement_check_limit_behavior import (
        EntitlementCheckLimitBehavior,
        EntitlementCheckLimitBehaviorLiteral,
    )
    from .entitlement_check_period import EntitlementCheckPeriod
    from .entitlement_check_reason import (
        EntitlementCheckReason,
        EntitlementCheckReasonLiteral,
    )
    from .entitlement_check_reason_type import (
        EntitlementCheckReasonType,
        EntitlementCheckReasonTypeLiteral,
    )
    from .entitlement_condition import EntitlementCondition
    from .entitlement_contribution import EntitlementContribution
    from .entitlement_effect import EntitlementEffect, EntitlementEffectLiteral
    from .entitlement_id import EntitlementId
    from .entitlement_level import EntitlementLevel, EntitlementLevelLiteral
    from .entitlement_level_state import EntitlementLevelState
    from .entitlement_list_response import EntitlementListResponse
    from .entitlement_overage_behavior import (
        EntitlementOverageBehavior,
        EntitlementOverageBehaviorLiteral,
    )
    from .entitlement_product_ref import EntitlementProductRef
    from .entitlement_snapshot import EntitlementSnapshot
    from .entitlement_spec_request import (
        EntitlementSpecRequest,
        EntitlementSpecRequestParam,
    )
    from .entitlement_tier import EntitlementTier, EntitlementTierLiteral
    from .entitlement_value import EntitlementValue, EntitlementValueParam
    from .error_code import ErrorCode, ErrorCodeLiteral
    from .event import Event, EventParam
    from .event_change_response import EventChangeResponse
    from .event_id import EventId
    from .event_type import EventType, EventTypeLiteral
    from .existing_price_ref import ExistingPriceRef, ExistingPriceRefParam
    from .existing_product_ref import ExistingProductRef, ExistingProductRefParam
    from .external_payment_method_config import (
        ExternalPaymentMethodConfig,
        ExternalPaymentMethodConfigParam,
    )
    from .extra_component import ExtraComponent, ExtraComponentParam
    from .extra_recurring_billing_type_enum import (
        ExtraRecurringBillingTypeEnum,
        ExtraRecurringBillingTypeEnumLiteral,
    )
    from .extra_recurring_fee_structure import (
        ExtraRecurringFeeStructure,
        ExtraRecurringFeeStructureParam,
    )
    from .extra_recurring_plan_fee import (
        ExtraRecurringPlanFee,
        ExtraRecurringPlanFeeParam,
    )
    from .extra_recurring_pricing import (
        ExtraRecurringPricing,
        ExtraRecurringPricingParam,
    )
    from .feature import Feature
    from .feature_id import FeatureId
    from .feature_kind import FeatureKind, FeatureKindLiteral
    from .feature_limit_spec import FeatureLimitSpec, FeatureLimitSpecParam
    from .feature_list_response import FeatureListResponse
    from .feature_policy import FeaturePolicy, FeaturePolicyParam
    from .feature_ref import FeatureRef
    from .feature_scope import FeatureScope, FeatureScopeLiteral
    from .feature_status import FeatureStatus, FeatureStatusLiteral
    from .feature_type import FeatureType, FeatureTypeParam
    from .feature_value_spec import FeatureValueSpec, FeatureValueSpecParam
    from .feature_value_type import FeatureValueType, FeatureValueTypeLiteral
    from .fee import Fee, FeeParam
    from .fee_credit_unit import FeeCreditUnit
    from .fixed_discount import FixedDiscount, FixedDiscountParam
    from .fixed_window_reset_period import (
        FixedWindowResetPeriod,
        FixedWindowResetPeriodParam,
    )
    from .get_checkout_session_response import GetCheckoutSessionResponse
    from .grouped_usage import GroupedUsage
    from .ingest_events_request import IngestEventsRequest, IngestEventsRequestParam
    from .ingest_events_response import IngestEventsResponse
    from .ingest_failure import IngestFailure
    from .introspection_request import IntrospectionRequest, IntrospectionRequestParam
    from .invoice import Invoice
    from .invoice_custom_properties_request import (
        InvoiceCustomPropertiesRequest,
        InvoiceCustomPropertiesRequestParam,
    )
    from .invoice_documents_event import InvoiceDocumentsEvent
    from .invoice_documents_event_data import InvoiceDocumentsEventData
    from .invoice_event import InvoiceEvent
    from .invoice_event_data import InvoiceEventData
    from .invoice_id import InvoiceId
    from .invoice_line_credit_unit import InvoiceLineCreditUnit
    from .invoice_line_item import InvoiceLineItem
    from .invoice_line_usage_breakdown import InvoiceLineUsageBreakdown
    from .invoice_line_usage_breakdown_item import InvoiceLineUsageBreakdownItem
    from .invoice_list_response import InvoiceListResponse
    from .invoice_payment_status import (
        InvoicePaymentStatus,
        InvoicePaymentStatusLiteral,
    )
    from .invoice_status import InvoiceStatus, InvoiceStatusLiteral
    from .invoice_type import InvoiceType, InvoiceTypeLiteral
    from .invoicing_entity_id import InvoicingEntityId
    from .issue_license_request import IssueLicenseRequest, IssueLicenseRequestParam
    from .issue_license_response import IssueLicenseResponse
    from .issue_offline_license_request import (
        IssueOfflineLicenseRequest,
        IssueOfflineLicenseRequestParam,
    )
    from .json_config_value import JsonConfigValue, JsonConfigValueParam
    from .ledger_entry import LedgerEntry
    from .ledger_entry_id import LedgerEntryId
    from .ledger_entry_type import LedgerEntryType, LedgerEntryTypeLiteral
    from .ledger_list_response import LedgerListResponse
    from .level_explain import LevelExplain
    from .license import License
    from .license_activation_code import LicenseActivationCode
    from .license_id import LicenseId
    from .license_list_response import LicenseListResponse
    from .license_signing_key import LicenseSigningKey
    from .license_signing_key_status import (
        LicenseSigningKeyStatus,
        LicenseSigningKeyStatusLiteral,
    )
    from .license_signing_keys_response import LicenseSigningKeysResponse
    from .license_status import LicenseStatus, LicenseStatusLiteral
    from .licensing_endpoints import LicensingEndpoints
    from .limit_counted_by import LimitCountedBy, LimitCountedByLiteral
    from .linked_segmentation_matrix import (
        LinkedSegmentationMatrix,
        LinkedSegmentationMatrixParam,
    )
    from .list_checkout_sessions_response import ListCheckoutSessionsResponse
    from .list_customer_usage_costs_granularity import (
        ListCustomerUsageCostsGranularity,
        ListCustomerUsageCostsGranularityLiteral,
    )
    from .list_subscription_usage_costs_granularity import (
        ListSubscriptionUsageCostsGranularity,
        ListSubscriptionUsageCostsGranularityLiteral,
    )
    from .matrix_dimension import MatrixDimension, MatrixDimensionParam
    from .matrix_plan_pricing import MatrixPlanPricing, MatrixPlanPricingParam
    from .matrix_pricing import MatrixPricing, MatrixPricingParam
    from .matrix_row import MatrixRow, MatrixRowParam
    from .metered_effective_entitlement_value import MeteredEffectiveEntitlementValue
    from .metered_entitlement_spec import MeteredEntitlementSpec
    from .metered_entitlement_usage import MeteredEntitlementUsage
    from .metered_entitlement_value import (
        MeteredEntitlementValue,
        MeteredEntitlementValueParam,
    )
    from .metered_feature_type import MeteredFeatureType, MeteredFeatureTypeParam
    from .metered_resolved_entitlement_value import MeteredResolvedEntitlementValue
    from .metric import Metric
    from .metric_dimension import MetricDimension, MetricDimensionParam
    from .metric_event import MetricEvent
    from .metric_event_data import MetricEventData
    from .metric_filter import MetricFilter, MetricFilterParam
    from .metric_filter_operator import (
        MetricFilterOperator,
        MetricFilterOperatorLiteral,
    )
    from .metric_list_response import MetricListResponse
    from .metric_segmentation_matrix import MetricSegmentationMatrix
    from .metric_summary import MetricSummary
    from .metric_usage import MetricUsage
    from .minimum_commitment import MinimumCommitment, MinimumCommitmentParam
    from .minimum_commitment_input import (
        MinimumCommitmentInput,
        MinimumCommitmentInputParam,
    )
    from .minimum_commitment_input_scope import (
        MinimumCommitmentInputScope,
        MinimumCommitmentInputScopeParam,
    )
    from .minimum_commitment_scope import (
        MinimumCommitmentScope,
        MinimumCommitmentScopeParam,
    )
    from .never_reset_period import NeverResetPeriod, NeverResetPeriodParam
    from .new_product_ref import NewProductRef, NewProductRefParam
    from .not_entitled_effective_entitlement_value import (
        NotEntitledEffectiveEntitlementValue,
    )
    from .number_config_value import NumberConfigValue, NumberConfigValueParam
    from .o_auth_app import OAuthApp
    from .o_auth_app_id import OAuthAppId
    from .o_auth_app_with_secret import OAuthAppWithSecret
    from .o_auth_apps_response import OAuthAppsResponse
    from .o_auth_error_code import OAuthErrorCode, OAuthErrorCodeLiteral
    from .o_auth_error_response import OAuthErrorResponse
    from .offer_application_source import (
        OfferApplicationSource,
        OfferApplicationSourceLiteral,
    )
    from .offer_applied_event_data import OfferAppliedEventData
    from .offer_applied_webhook_event import OfferAppliedWebhookEvent
    from .offer_grant_end_reason import OfferGrantEndReason, OfferGrantEndReasonLiteral
    from .offer_grant_ended_event_data import OfferGrantEndedEventData
    from .offer_grant_ended_webhook_event import OfferGrantEndedWebhookEvent
    from .offer_grant_id import OfferGrantId
    from .offer_grant_type import OfferGrantType, OfferGrantTypeLiteral
    from .offer_id import OfferId
    from .offline_license import OfflineLicense
    from .onboarding_link_response import OnboardingLinkResponse
    from .onboarding_mode import OnboardingMode, OnboardingModeLiteral
    from .one_time_fee import OneTimeFee
    from .one_time_fee_structure import OneTimeFeeStructure, OneTimeFeeStructureParam
    from .one_time_plan_fee import OneTimePlanFee, OneTimePlanFeeParam
    from .one_time_pricing import OneTimePricing, OneTimePricingParam
    from .online_method_config import OnlineMethodConfig, OnlineMethodConfigParam
    from .online_methods_config import OnlineMethodsConfig, OnlineMethodsConfigParam
    from .online_payment_method_config import (
        OnlinePaymentMethodConfig,
        OnlinePaymentMethodConfigParam,
    )
    from .organization_id import OrganizationId
    from .package_plan_pricing import PackagePlanPricing, PackagePlanPricingParam
    from .package_pricing import PackagePricing, PackagePricingParam
    from .pagination_response import PaginationResponse
    from .patch_plan_request import PatchPlanRequest, PatchPlanRequestParam
    from .patch_wallet_request import PatchWalletRequest, PatchWalletRequestParam
    from .payment_event import PaymentEvent
    from .payment_method_info import PaymentMethodInfo
    from .payment_method_type_enum import (
        PaymentMethodTypeEnum,
        PaymentMethodTypeEnumLiteral,
    )
    from .payment_methods_config import PaymentMethodsConfig, PaymentMethodsConfigParam
    from .payment_status_enum import PaymentStatusEnum, PaymentStatusEnumLiteral
    from .payment_transaction_id import PaymentTransactionId
    from .payment_type_enum import PaymentTypeEnum, PaymentTypeEnumLiteral
    from .pending_scheduled_event import PendingScheduledEvent
    from .per_unit_plan_pricing import PerUnitPlanPricing, PerUnitPlanPricingParam
    from .per_unit_pricing import PerUnitPricing, PerUnitPricingParam
    from .percentage_discount import PercentageDiscount, PercentageDiscountParam
    from .percentage_pricing import PercentagePricing, PercentagePricingParam
    from .plan import Plan
    from .plan_add_on_input import PlanAddOnInput, PlanAddOnInputParam
    from .plan_event import PlanEvent
    from .plan_event_data import PlanEventData
    from .plan_fee_credit_unit import PlanFeeCreditUnit, PlanFeeCreditUnitParam
    from .plan_id import PlanId
    from .plan_list_response import PlanListResponse
    from .plan_option import PlanOption
    from .plan_option_id import PlanOptionId
    from .plan_status_enum import PlanStatusEnum, PlanStatusEnumLiteral
    from .plan_type_enum import PlanTypeEnum, PlanTypeEnumLiteral
    from .plan_usage_pricing_model import (
        PlanUsagePricingModel,
        PlanUsagePricingModelParam,
    )
    from .plan_usage_pricing_model_dynamic import (
        PlanUsagePricingModelDynamic,
        PlanUsagePricingModelDynamicParam,
    )
    from .plan_version_id import PlanVersionId
    from .plan_version_list_response import PlanVersionListResponse
    from .plan_version_summary import PlanVersionSummary
    from .policy_at_limit import PolicyAtLimit, PolicyAtLimitLiteral
    from .policy_period import PolicyPeriod, PolicyPeriodParam
    from .policy_resets import PolicyResets, PolicyResetsLiteral
    from .price_change_event_data import PriceChangeEventData
    from .price_change_line import PriceChangeLine
    from .price_change_webhook_event import PriceChangeWebhookEvent
    from .price_component import PriceComponent
    from .price_component_id import PriceComponentId
    from .price_component_input import PriceComponentInput, PriceComponentInputParam
    from .price_entry import PriceEntry, PriceEntryParam
    from .price_id import PriceId
    from .price_input import PriceInput, PriceInputParam
    from .price_line_change import PriceLineChange, PriceLineChangeLiteral
    from .pricing import Pricing, PricingParam
    from .product import Product
    from .product_event import ProductEvent
    from .product_event_data import ProductEventData
    from .product_family import ProductFamily
    from .product_family_create_request import (
        ProductFamilyCreateRequest,
        ProductFamilyCreateRequestParam,
    )
    from .product_family_id import ProductFamilyId
    from .product_family_list_response import ProductFamilyListResponse
    from .product_fee_structure import ProductFeeStructure, ProductFeeStructureParam
    from .product_fee_type_enum import ProductFeeTypeEnum, ProductFeeTypeEnumLiteral
    from .product_id import ProductId
    from .product_list_response import ProductListResponse
    from .product_ref import ProductRef, ProductRefParam
    from .products_scope import ProductsScope, ProductsScopeParam
    from .property_config import PropertyConfig, PropertyConfigParam
    from .quote_event import QuoteEvent
    from .quote_event_data import QuoteEventData
    from .quote_id import QuoteId
    from .rate_card_plan_pricing import RateCardPlanPricing, RateCardPlanPricingParam
    from .rate_card_pricing import RateCardPricing, RateCardPricingParam
    from .rate_card_unmatched import RateCardUnmatched, RateCardUnmatchedLiteral
    from .rate_fee import RateFee
    from .rate_fee_structure import RateFeeStructure, RateFeeStructureParam
    from .rate_plan_fee import RatePlanFee, RatePlanFeeParam
    from .rate_pricing import RatePricing, RatePricingParam
    from .record_invoice_payment_request import (
        RecordInvoicePaymentRequest,
        RecordInvoicePaymentRequestParam,
    )
    from .recurring_fee import RecurringFee
    from .refund_event_data import RefundEventData
    from .refund_mode import RefundMode, RefundModeLiteral
    from .renewal_mode import RenewalMode, RenewalModeLiteral
    from .renewal_source import RenewalSource, RenewalSourceLiteral
    from .renewal_upcoming_event_data import RenewalUpcomingEventData
    from .renewal_upcoming_webhook_event import RenewalUpcomingWebhookEvent
    from .replace_plan_request import ReplacePlanRequest, ReplacePlanRequestParam
    from .reset_period import ResetPeriod, ResetPeriodParam
    from .resolved_entitlement import ResolvedEntitlement
    from .resolved_entitlement_list_response import ResolvedEntitlementListResponse
    from .resolved_entitlement_value import ResolvedEntitlementValue
    from .resource_id import ResourceId
    from .resource_type_id import ResourceTypeId
    from .rest_error_response import RestErrorResponse
    from .retention_contact_request_event_data import RetentionContactRequestEventData
    from .retention_contact_request_webhook_event import (
        RetentionContactRequestWebhookEvent,
    )
    from .retention_offer_kind import RetentionOfferKind, RetentionOfferKindLiteral
    from .retention_outcome import RetentionOutcome, RetentionOutcomeLiteral
    from .retention_session_event_data import RetentionSessionEventData
    from .retention_session_id import RetentionSessionId
    from .retention_session_webhook_event import RetentionSessionWebhookEvent
    from .reversal_kind import ReversalKind, ReversalKindLiteral
    from .reverse_invoice_payment_request import (
        ReverseInvoicePaymentRequest,
        ReverseInvoicePaymentRequestParam,
    )
    from .revocation_request import RevocationRequest, RevocationRequestParam
    from .revoke_license_request import RevokeLicenseRequest, RevokeLicenseRequestParam
    from .rollout_id import RolloutId
    from .rotated_secret import RotatedSecret
    from .scheduled_event_id import ScheduledEventId
    from .scheduled_event_type import ScheduledEventType, ScheduledEventTypeLiteral
    from .select_option import SelectOption, SelectOptionParam
    from .shipping_address import ShippingAddress, ShippingAddressParam
    from .sliding_window_reset_period import (
        SlidingWindowResetPeriod,
        SlidingWindowResetPeriodParam,
    )
    from .slot_downgrade_policy_enum import (
        SlotDowngradePolicyEnum,
        SlotDowngradePolicyEnumLiteral,
    )
    from .slot_fee import SlotFee
    from .slot_fee_structure import SlotFeeStructure, SlotFeeStructureParam
    from .slot_plan_fee import SlotPlanFee, SlotPlanFeeParam
    from .slot_pricing import SlotPricing, SlotPricingParam
    from .slot_upgrade_policy_enum import (
        SlotUpgradePolicyEnum,
        SlotUpgradePolicyEnumLiteral,
    )
    from .snapshot_entitlement import SnapshotEntitlement
    from .snapshot_level import SnapshotLevel
    from .spend_limit_alert_event_data import SpendLimitAlertEventData
    from .spend_limit_alert_webhook_event import SpendLimitAlertWebhookEvent
    from .spend_limit_id import SpendLimitId
    from .sub_line_item import SubLineItem
    from .subscription import Subscription
    from .subscription_activation_condition_enum import (
        SubscriptionActivationConditionEnum,
        SubscriptionActivationConditionEnumLiteral,
    )
    from .subscription_add_on import SubscriptionAddOn
    from .subscription_add_on_customization import (
        SubscriptionAddOnCustomization,
        SubscriptionAddOnCustomizationParam,
    )
    from .subscription_add_on_id import SubscriptionAddOnId
    from .subscription_add_on_parameterization import (
        SubscriptionAddOnParameterization,
        SubscriptionAddOnParameterizationParam,
    )
    from .subscription_add_on_price_override import (
        SubscriptionAddOnPriceOverride,
        SubscriptionAddOnPriceOverrideParam,
    )
    from .subscription_component import SubscriptionComponent
    from .subscription_coupon import SubscriptionCoupon
    from .subscription_create_request import (
        SubscriptionCreateRequest,
        SubscriptionCreateRequestParam,
    )
    from .subscription_credit import SubscriptionCredit
    from .subscription_details import SubscriptionDetails
    from .subscription_event import SubscriptionEvent
    from .subscription_event_data import SubscriptionEventData
    from .subscription_fee import SubscriptionFee
    from .subscription_fee_billing_period_enum import (
        SubscriptionFeeBillingPeriodEnum,
        SubscriptionFeeBillingPeriodEnumLiteral,
    )
    from .subscription_grant import SubscriptionGrant
    from .subscription_id import SubscriptionId
    from .subscription_list_response import SubscriptionListResponse
    from .subscription_origin import SubscriptionOrigin, SubscriptionOriginLiteral
    from .subscription_status_enum import (
        SubscriptionStatusEnum,
        SubscriptionStatusEnumLiteral,
    )
    from .subscription_update_request import (
        SubscriptionUpdateRequest,
        SubscriptionUpdateRequestParam,
    )
    from .subscription_update_response import SubscriptionUpdateResponse
    from .subscription_update_type import (
        SubscriptionUpdateType,
        SubscriptionUpdateTypeLiteral,
    )
    from .tax_breakdown_item import TaxBreakdownItem
    from .tax_exemption_type import TaxExemptionType, TaxExemptionTypeLiteral
    from .tenant_id import TenantId
    from .term_rate import TermRate, TermRateParam
    from .text_config_value import TextConfigValue, TextConfigValueParam
    from .tier_row import TierRow, TierRowParam
    from .tiered_plan_pricing import TieredPlanPricing, TieredPlanPricingParam
    from .tiered_pricing import TieredPricing, TieredPricingParam
    from .token_introspection_response import TokenIntrospectionResponse
    from .token_request import TokenRequest, TokenRequestParam
    from .token_response import TokenResponse
    from .top_up_collection import TopUpCollection, TopUpCollectionLiteral
    from .top_up_response import TopUpResponse
    from .top_up_status import TopUpStatus, TopUpStatusLiteral
    from .transaction import Transaction
    from .trial_config import TrialConfig, TrialConfigParam
    from .trial_end_outcome import TrialEndOutcome, TrialEndOutcomeLiteral
    from .trial_ended_event_data import TrialEndedEventData
    from .trial_ended_webhook_event import TrialEndedWebhookEvent
    from .trial_ending_event_data import TrialEndingEventData
    from .trial_ending_webhook_event import TrialEndingWebhookEvent
    from .unattributed_metric_usage import UnattributedMetricUsage
    from .unattributed_usage_response import UnattributedUsageResponse
    from .unit_conversion import UnitConversion, UnitConversionParam
    from .unit_conversion_rounding_enum import (
        UnitConversionRoundingEnum,
        UnitConversionRoundingEnumLiteral,
    )
    from .update_add_on_request import UpdateAddOnRequest, UpdateAddOnRequestParam
    from .update_coupon_request import UpdateCouponRequest, UpdateCouponRequestParam
    from .update_entitlement_request import (
        UpdateEntitlementRequest,
        UpdateEntitlementRequestParam,
    )
    from .update_feature_request import UpdateFeatureRequest, UpdateFeatureRequestParam
    from .update_metric_request import UpdateMetricRequest, UpdateMetricRequestParam
    from .update_product_request import UpdateProductRequest, UpdateProductRequestParam
    from .update_webhook_endpoint_request import (
        UpdateWebhookEndpointRequest,
        UpdateWebhookEndpointRequestParam,
    )
    from .usage_at_zero import UsageAtZero, UsageAtZeroLiteral
    from .usage_cost import UsageCost
    from .usage_cost_list_response import UsageCostListResponse
    from .usage_cost_row import UsageCostRow
    from .usage_cost_unit import UsageCostUnit, UsageCostUnitLiteral
    from .usage_event import UsageEvent
    from .usage_event_list_response import UsageEventListResponse
    from .usage_fee import UsageFee
    from .usage_fee_structure import UsageFeeStructure, UsageFeeStructureParam
    from .usage_filter import UsageFilter, UsageFilterParam
    from .usage_limit_id import UsageLimitId
    from .usage_model_enum import UsageModelEnum, UsageModelEnumLiteral
    from .usage_plan_fee import UsagePlanFee, UsagePlanFeeParam
    from .usage_pricing import UsagePricing, UsagePricingParam
    from .usage_pricing_model import UsagePricingModel, UsagePricingModelParam
    from .usage_pricing_model_dynamic import (
        UsagePricingModelDynamic,
        UsagePricingModelDynamicParam,
    )
    from .usage_response import UsageResponse
    from .usage_source import UsageSource, UsageSourceLiteral
    from .void_event_request import VoidEventRequest, VoidEventRequestParam
    from .volume_plan_pricing import VolumePlanPricing, VolumePlanPricingParam
    from .volume_pricing import VolumePricing, VolumePricingParam
    from .wallet import Wallet
    from .wallet_balance_low_event import WalletBalanceLowEvent
    from .wallet_balance_low_event_data import WalletBalanceLowEventData
    from .wallet_check import WalletCheck
    from .wallet_credit_recovered_event import WalletCreditRecoveredEvent
    from .wallet_credit_recovered_event_data import WalletCreditRecoveredEventData
    from .wallet_credit_unrecovered_event import WalletCreditUnrecoveredEvent
    from .wallet_credit_unrecovered_event_data import WalletCreditUnrecoveredEventData
    from .wallet_debited_event import WalletDebitedEvent
    from .wallet_debited_event_data import WalletDebitedEventData
    from .wallet_depleted_event import WalletDepletedEvent
    from .wallet_depleted_event_data import WalletDepletedEventData
    from .wallet_funded_event import WalletFundedEvent
    from .wallet_funded_event_data import WalletFundedEventData
    from .wallet_list_response import WalletListResponse
    from .wallet_recovered_event import WalletRecoveredEvent
    from .wallet_recovered_event_data import WalletRecoveredEventData
    from .webhook_delivery import WebhookDelivery
    from .webhook_delivery_id import WebhookDeliveryId
    from .webhook_delivery_list_response import WebhookDeliveryListResponse
    from .webhook_delivery_status import (
        WebhookDeliveryStatus,
        WebhookDeliveryStatusLiteral,
    )
    from .webhook_endpoint import WebhookEndpoint
    from .webhook_endpoint_disabled_reason import (
        WebhookEndpointDisabledReason,
        WebhookEndpointDisabledReasonLiteral,
    )
    from .webhook_endpoint_id import WebhookEndpointId
    from .webhook_endpoint_list_response import WebhookEndpointListResponse
    from .webhook_endpoint_secret import WebhookEndpointSecret
    from .webhook_header import WebhookHeader
    from .webhook_header_input import WebhookHeaderInput, WebhookHeaderInputParam
    from .webhook_out_spend_limit_action import (
        WebhookOutSpendLimitAction,
        WebhookOutSpendLimitActionLiteral,
    )
    from .webhook_out_spend_limit_set_by import (
        WebhookOutSpendLimitSetBy,
        WebhookOutSpendLimitSetByLiteral,
    )

_MODULES: _builtins.dict[_builtins.str, _builtins.str] = {
    "Actor": "actor",
    "ActorType": "actor_type",
    "ActorTypeLiteral": "actor_type",
    "AddOn": "add_on",
    "AddOnEvent": "add_on_event",
    "AddOnEventData": "add_on_event_data",
    "AddOnId": "add_on_id",
    "AddOnListResponse": "add_on_list_response",
    "Address": "address",
    "AddressParam": "address",
    "AlertId": "alert_id",
    "AlertTriggeredEventData": "alert_triggered_event_data",
    "AlertTriggeredWebhookEvent": "alert_triggered_webhook_event",
    "AllComponentsScope": "all_components_scope",
    "AllComponentsScopeParam": "all_components_scope",
    "AmendEventRequest": "amend_event_request",
    "AmendEventRequestParam": "amend_event_request",
    "AppCountExplain": "app_count_explain",
    "AppCountedEffectiveEntitlementValue": "app_counted_effective_entitlement_value",
    "AppliedCoupon": "applied_coupon",
    "AppliedCouponDetailed": "applied_coupon_detailed",
    "AppliedCouponId": "applied_coupon_id",
    "AttributedTo": "attributed_to",
    "AttributedToParam": "attributed_to",
    "AttributedToCustomerVariant": "attributed_to_customer_variant",
    "AttributedToCustomerVariantParam": "attributed_to_customer_variant",
    "AttributedToTypeVariant": "attributed_to_type_variant",
    "AttributedToTypeVariantParam": "attributed_to_type_variant",
    "AutoTopUp": "auto_top_up",
    "AutoTopUpCapReachedEvent": "auto_top_up_cap_reached_event",
    "AutoTopUpCapReachedEventData": "auto_top_up_cap_reached_event_data",
    "AutoTopUpConsentChangedEvent": "auto_top_up_consent_changed_event",
    "AutoTopUpConsentChangedEventData": "auto_top_up_consent_changed_event_data",
    "AutoTopUpEvent": "auto_top_up_event",
    "AutoTopUpEventData": "auto_top_up_event_data",
    "AutoTopUpMethod": "auto_top_up_method",
    "AutoTopUpMethodLiteral": "auto_top_up_method",
    "AutoTopUpStatus": "auto_top_up_status",
    "AutoTopUpStatusLiteral": "auto_top_up_status",
    "AutoTopUpWriteRequest": "auto_top_up_write_request",
    "AutoTopUpWriteRequestParam": "auto_top_up_write_request",
    "AvailableParameters": "available_parameters",
    "BankAccountId": "bank_account_id",
    "BankTransferPaymentMethodConfig": "bank_transfer_payment_method_config",
    "BankTransferPaymentMethodConfigParam": "bank_transfer_payment_method_config",
    "BatchJobChunkId": "batch_job_chunk_id",
    "BatchJobDetailResponse": "batch_job_detail_response",
    "BatchJobFailuresResponse": "batch_job_failures_response",
    "BatchJobId": "batch_job_id",
    "BatchJobItemFailureResponse": "batch_job_item_failure_response",
    "BatchJobListResponse": "batch_job_list_response",
    "BatchJobResponse": "batch_job_response",
    "BatchJobStatus": "batch_job_status",
    "BatchJobStatusLiteral": "batch_job_status",
    "BatchJobType": "batch_job_type",
    "BatchJobTypeLiteral": "batch_job_type",
    "BillableMetricId": "billable_metric_id",
    "BillingConfig": "billing_config",
    "BillingConfigParam": "billing_config",
    "BillingCycleResetPeriod": "billing_cycle_reset_period",
    "BillingCycleResetPeriodParam": "billing_cycle_reset_period",
    "BillingMetricAggregateEnum": "billing_metric_aggregate_enum",
    "BillingMetricAggregateEnumLiteral": "billing_metric_aggregate_enum",
    "BillingPeriodEnum": "billing_period_enum",
    "BillingPeriodEnumLiteral": "billing_period_enum",
    "BillingType": "billing_type",
    "BillingTypeLiteral": "billing_type",
    "BillingTypeEnum": "billing_type_enum",
    "BillingTypeEnumLiteral": "billing_type_enum",
    "BooleanConfigValue": "boolean_config_value",
    "BooleanConfigValueParam": "boolean_config_value",
    "BooleanEffectiveEntitlementValue": "boolean_effective_entitlement_value",
    "BooleanEntitlementValue": "boolean_entitlement_value",
    "BooleanEntitlementValueParam": "boolean_entitlement_value",
    "BooleanFeatureType": "boolean_feature_type",
    "BooleanFeatureTypeParam": "boolean_feature_type",
    "BooleanResolvedEntitlementValue": "boolean_resolved_entitlement_value",
    "CalendarResetPeriod": "calendar_reset_period",
    "CalendarResetPeriodParam": "calendar_reset_period",
    "CalendarUnit": "calendar_unit",
    "CalendarUnitLiteral": "calendar_unit",
    "CancelCheckoutSessionResponse": "cancel_checkout_session_response",
    "CancelSubscriptionRequest": "cancel_subscription_request",
    "CancelSubscriptionRequestParam": "cancel_subscription_request",
    "CancelSubscriptionResponse": "cancel_subscription_response",
    "CapacityFee": "capacity_fee",
    "CapacityFeeStructure": "capacity_fee_structure",
    "CapacityFeeStructureParam": "capacity_fee_structure",
    "CapacityPlanFee": "capacity_plan_fee",
    "CapacityPlanFeeParam": "capacity_plan_fee",
    "CapacityPricing": "capacity_pricing",
    "CapacityPricingParam": "capacity_pricing",
    "CapacityThreshold": "capacity_threshold",
    "CapacityThresholdParam": "capacity_threshold",
    "CheckoutPaymentKeptAsCreditEvent": "checkout_payment_kept_as_credit_event",
    "CheckoutPaymentKeptAsCreditEventData": "checkout_payment_kept_as_credit_event_data",
    "CheckoutSession": "checkout_session",
    "CheckoutSessionId": "checkout_session_id",
    "CheckoutSessionStatus": "checkout_session_status",
    "CheckoutSessionStatusLiteral": "checkout_session_status",
    "CheckoutType": "checkout_type",
    "CheckoutTypeLiteral": "checkout_type",
    "ComponentOverride": "component_override",
    "ComponentOverrideParam": "component_override",
    "ComponentParameterization": "component_parameterization",
    "ComponentParameterizationParam": "component_parameterization",
    "ComponentParameters": "component_parameters",
    "ComponentParametersParam": "component_parameters",
    "ComponentsScope": "components_scope",
    "ComponentsScopeParam": "components_scope",
    "ConfigEffectiveEntitlementValue": "config_effective_entitlement_value",
    "ConfigEntitlementValue": "config_entitlement_value",
    "ConfigEntitlementValueParam": "config_entitlement_value",
    "ConfigFeatureType": "config_feature_type",
    "ConfigFeatureTypeParam": "config_feature_type",
    "ConfigResolvedEntitlementValue": "config_resolved_entitlement_value",
    "ConfigValue": "config_value",
    "ConfigValueParam": "config_value",
    "ConfigValueType": "config_value_type",
    "ConfigValueTypeLiteral": "config_value_type",
    "ConnectedAccount": "connected_account",
    "ConnectedAccountId": "connected_account_id",
    "ConnectedAccountsResponse": "connected_accounts_response",
    "ConnectionStatus": "connection_status",
    "ConnectionStatusLiteral": "connection_status",
    "ConnectionType": "connection_type",
    "ConnectionTypeLiteral": "connection_type",
    "CountryCode": "country_code",
    "Coupon": "coupon",
    "CouponCreditScope": "coupon_credit_scope",
    "CouponCreditScopeLiteral": "coupon_credit_scope",
    "CouponDiscount": "coupon_discount",
    "CouponDiscountParam": "coupon_discount",
    "CouponEvent": "coupon_event",
    "CouponEventData": "coupon_event_data",
    "CouponFilter": "coupon_filter",
    "CouponFilterLiteral": "coupon_filter",
    "CouponId": "coupon_id",
    "CouponLineItem": "coupon_line_item",
    "CouponListResponse": "coupon_list_response",
    "CreateAddOnRequest": "create_add_on_request",
    "CreateAddOnRequestParam": "create_add_on_request",
    "CreateCheckoutSessionRequest": "create_checkout_session_request",
    "CreateCheckoutSessionRequestParam": "create_checkout_session_request",
    "CreateCheckoutSessionResponse": "create_checkout_session_response",
    "CreateConnectedAccountRequest": "create_connected_account_request",
    "CreateConnectedAccountRequestParam": "create_connected_account_request",
    "CreateConnectedAccountResponse": "create_connected_account_response",
    "CreateCouponRequest": "create_coupon_request",
    "CreateCouponRequestParam": "create_coupon_request",
    "CreateCreditGrantRequest": "create_credit_grant_request",
    "CreateCreditGrantRequestParam": "create_credit_grant_request",
    "CreateEntitlementsRequest": "create_entitlements_request",
    "CreateEntitlementsRequestParam": "create_entitlements_request",
    "CreateFeatureRequest": "create_feature_request",
    "CreateFeatureRequestParam": "create_feature_request",
    "CreateMetricRequest": "create_metric_request",
    "CreateMetricRequestParam": "create_metric_request",
    "CreateOAuthAppRequest": "create_o_auth_app_request",
    "CreateOAuthAppRequestParam": "create_o_auth_app_request",
    "CreateOnboardingLinkRequest": "create_onboarding_link_request",
    "CreateOnboardingLinkRequestParam": "create_onboarding_link_request",
    "CreatePlanRequest": "create_plan_request",
    "CreatePlanRequestParam": "create_plan_request",
    "CreateProductRequest": "create_product_request",
    "CreateProductRequestParam": "create_product_request",
    "CreateSubscriptionAddOn": "create_subscription_add_on",
    "CreateSubscriptionAddOnParam": "create_subscription_add_on",
    "CreateSubscriptionComponents": "create_subscription_components",
    "CreateSubscriptionComponentsParam": "create_subscription_components",
    "CreateTopUpRequest": "create_top_up_request",
    "CreateTopUpRequestParam": "create_top_up_request",
    "CreateWebhookEndpointRequest": "create_webhook_endpoint_request",
    "CreateWebhookEndpointRequestParam": "create_webhook_endpoint_request",
    "CreatedWebhookEndpoint": "created_webhook_endpoint",
    "CreditAppliesTo": "credit_applies_to",
    "CreditAppliesToLiteral": "credit_applies_to",
    "CreditBalanceEffectiveEntitlementValue": "credit_balance_effective_entitlement_value",
    "CreditBalanceExplain": "credit_balance_explain",
    "CreditCap": "credit_cap",
    "CreditCapParam": "credit_cap",
    "CreditCaps": "credit_caps",
    "CreditCapsParam": "credit_caps",
    "CreditCost": "credit_cost",
    "CreditCostRequest": "credit_cost_request",
    "CreditCostRequestParam": "credit_cost_request",
    "CreditDiscount": "credit_discount",
    "CreditDiscountParam": "credit_discount",
    "CreditExhaustedRule": "credit_exhausted_rule",
    "CreditExhaustedRuleParam": "credit_exhausted_rule",
    "CreditExhaustedRuleInvoice": "credit_exhausted_rule_invoice",
    "CreditExhaustedRuleInvoiceParam": "credit_exhausted_rule_invoice",
    "CreditExhaustedRulePause": "credit_exhausted_rule_pause",
    "CreditExhaustedRulePauseParam": "credit_exhausted_rule_pause",
    "CreditExpiryUnit": "credit_expiry_unit",
    "CreditExpiryUnitLiteral": "credit_expiry_unit",
    "CreditFee": "credit_fee",
    "CreditFeeStructure": "credit_fee_structure",
    "CreditFeeStructureParam": "credit_fee_structure",
    "CreditGrant": "credit_grant",
    "CreditGrantExpiredEvent": "credit_grant_expired_event",
    "CreditGrantExpiredEventData": "credit_grant_expired_event_data",
    "CreditGrantId": "credit_grant_id",
    "CreditGrantKind": "credit_grant_kind",
    "CreditGrantKindLiteral": "credit_grant_kind",
    "CreditGrantLapseReason": "credit_grant_lapse_reason",
    "CreditGrantLapseReasonLiteral": "credit_grant_lapse_reason",
    "CreditGrantListResponse": "credit_grant_list_response",
    "CreditGrantSource": "credit_grant_source",
    "CreditGrantSourceLiteral": "credit_grant_source",
    "CreditGrantStatus": "credit_grant_status",
    "CreditGrantStatusLiteral": "credit_grant_status",
    "CreditGrantType": "credit_grant_type",
    "CreditGrantTypeLiteral": "credit_grant_type",
    "CreditGrantUpdatedEvent": "credit_grant_updated_event",
    "CreditGrantUpdatedEventData": "credit_grant_updated_event_data",
    "CreditNote": "credit_note",
    "CreditNoteCustomPropertiesRequest": "credit_note_custom_properties_request",
    "CreditNoteCustomPropertiesRequestParam": "credit_note_custom_properties_request",
    "CreditNoteEvent": "credit_note_event",
    "CreditNoteEventData": "credit_note_event_data",
    "CreditNoteId": "credit_note_id",
    "CreditNoteListResponse": "credit_note_list_response",
    "CreditNoteStatus": "credit_note_status",
    "CreditNoteStatusLiteral": "credit_note_status",
    "CreditPackExpiry": "credit_pack_expiry",
    "CreditPackExpiryParam": "credit_pack_expiry",
    "CreditPackRollover": "credit_pack_rollover",
    "CreditPackRolloverParam": "credit_pack_rollover",
    "CreditPackUnit": "credit_pack_unit",
    "CreditPlanFee": "credit_plan_fee",
    "CreditPlanFeeParam": "credit_plan_fee",
    "CreditType": "credit_type",
    "CreditTypeLiteral": "credit_type",
    "CreditUnit": "credit_unit",
    "CreditUnitCreateRequest": "credit_unit_create_request",
    "CreditUnitCreateRequestParam": "credit_unit_create_request",
    "CreditUnitListResponse": "credit_unit_list_response",
    "CreditUnitPrice": "credit_unit_price",
    "CreditUnitPriceListResponse": "credit_unit_price_list_response",
    "CreditUnitPriceSetRequest": "credit_unit_price_set_request",
    "CreditUnitPriceSetRequestParam": "credit_unit_price_set_request",
    "CreditUnitUpdateRequest": "credit_unit_update_request",
    "CreditUnitUpdateRequestParam": "credit_unit_update_request",
    "Currency": "currency",
    "CurrencyLiteral": "currency",
    "CustomPropertyDefinition": "custom_property_definition",
    "CustomPropertyDefinitionCreateRequest": "custom_property_definition_create_request",
    "CustomPropertyDefinitionCreateRequestParam": "custom_property_definition_create_request",
    "CustomPropertyDefinitionId": "custom_property_definition_id",
    "CustomPropertyDefinitionListResponse": "custom_property_definition_list_response",
    "CustomPropertyDefinitionUpdateRequest": "custom_property_definition_update_request",
    "CustomPropertyDefinitionUpdateRequestParam": "custom_property_definition_update_request",
    "CustomPropertyEntityType": "custom_property_entity_type",
    "CustomPropertyEntityTypeLiteral": "custom_property_entity_type",
    "CustomPropertyType": "custom_property_type",
    "CustomPropertyTypeLiteral": "custom_property_type",
    "CustomTaxRate": "custom_tax_rate",
    "CustomTaxRateParam": "custom_tax_rate",
    "Customer": "customer",
    "CustomerCreateRequest": "customer_create_request",
    "CustomerCreateRequestParam": "customer_create_request",
    "CustomerDetails": "customer_details",
    "CustomerEvent": "customer_event",
    "CustomerEventData": "customer_event_data",
    "CustomerId": "customer_id",
    "CustomerListResponse": "customer_list_response",
    "CustomerPatchRequest": "customer_patch_request",
    "CustomerPatchRequestParam": "customer_patch_request",
    "CustomerPaymentMethodId": "customer_payment_method_id",
    "CustomerPortalScope": "customer_portal_scope",
    "CustomerPortalScopeLiteral": "customer_portal_scope",
    "CustomerPortalTokenRequest": "customer_portal_token_request",
    "CustomerPortalTokenRequestParam": "customer_portal_token_request",
    "CustomerPortalTokenResponse": "customer_portal_token_response",
    "CustomerSignalEventData": "customer_signal_event_data",
    "CustomerSignalWebhookEvent": "customer_signal_webhook_event",
    "CustomerType": "customer_type",
    "CustomerTypeLiteral": "customer_type",
    "CustomerUpdateRequest": "customer_update_request",
    "CustomerUpdateRequestParam": "customer_update_request",
    "DecidingCandidate": "deciding_candidate",
    "DeclineKind": "decline_kind",
    "DeclineKindLiteral": "decline_kind",
    "DimensionRate": "dimension_rate",
    "DimensionRateParam": "dimension_rate",
    "DimensionRatesPlanPricing": "dimension_rates_plan_pricing",
    "DimensionRatesPlanPricingParam": "dimension_rates_plan_pricing",
    "DiscardReason": "discard_reason",
    "DiscardReasonLiteral": "discard_reason",
    "DoubleSegmentationMatrix": "double_segmentation_matrix",
    "DoubleSegmentationMatrixParam": "double_segmentation_matrix",
    "EInvoicingFinding": "e_invoicing_finding",
    "EInvoicingStatus": "e_invoicing_status",
    "EInvoicingStatusLiteral": "e_invoicing_status",
    "EffectiveEntitlement": "effective_entitlement",
    "EffectiveEntitlementListResponse": "effective_entitlement_list_response",
    "EffectiveEntitlementValue": "effective_entitlement_value",
    "ElectronicAddress": "electronic_address",
    "ElectronicAddressParam": "electronic_address",
    "Entitlement": "entitlement",
    "EntitlementCheck": "entitlement_check",
    "EntitlementCheckFeature": "entitlement_check_feature",
    "EntitlementCheckLimit": "entitlement_check_limit",
    "EntitlementCheckLimitBehavior": "entitlement_check_limit_behavior",
    "EntitlementCheckLimitBehaviorLiteral": "entitlement_check_limit_behavior",
    "EntitlementCheckPeriod": "entitlement_check_period",
    "EntitlementCheckReason": "entitlement_check_reason",
    "EntitlementCheckReasonLiteral": "entitlement_check_reason",
    "EntitlementCheckReasonType": "entitlement_check_reason_type",
    "EntitlementCheckReasonTypeLiteral": "entitlement_check_reason_type",
    "EntitlementCondition": "entitlement_condition",
    "EntitlementContribution": "entitlement_contribution",
    "EntitlementEffect": "entitlement_effect",
    "EntitlementEffectLiteral": "entitlement_effect",
    "EntitlementId": "entitlement_id",
    "EntitlementLevel": "entitlement_level",
    "EntitlementLevelLiteral": "entitlement_level",
    "EntitlementLevelState": "entitlement_level_state",
    "EntitlementListResponse": "entitlement_list_response",
    "EntitlementOverageBehavior": "entitlement_overage_behavior",
    "EntitlementOverageBehaviorLiteral": "entitlement_overage_behavior",
    "EntitlementProductRef": "entitlement_product_ref",
    "EntitlementSnapshot": "entitlement_snapshot",
    "EntitlementSpecRequest": "entitlement_spec_request",
    "EntitlementSpecRequestParam": "entitlement_spec_request",
    "EntitlementTier": "entitlement_tier",
    "EntitlementTierLiteral": "entitlement_tier",
    "EntitlementValue": "entitlement_value",
    "EntitlementValueParam": "entitlement_value",
    "ErrorCode": "error_code",
    "ErrorCodeLiteral": "error_code",
    "Event": "event",
    "EventParam": "event",
    "EventChangeResponse": "event_change_response",
    "EventId": "event_id",
    "EventType": "event_type",
    "EventTypeLiteral": "event_type",
    "ExistingPriceRef": "existing_price_ref",
    "ExistingPriceRefParam": "existing_price_ref",
    "ExistingProductRef": "existing_product_ref",
    "ExistingProductRefParam": "existing_product_ref",
    "ExternalPaymentMethodConfig": "external_payment_method_config",
    "ExternalPaymentMethodConfigParam": "external_payment_method_config",
    "ExtraComponent": "extra_component",
    "ExtraComponentParam": "extra_component",
    "ExtraRecurringBillingTypeEnum": "extra_recurring_billing_type_enum",
    "ExtraRecurringBillingTypeEnumLiteral": "extra_recurring_billing_type_enum",
    "ExtraRecurringFeeStructure": "extra_recurring_fee_structure",
    "ExtraRecurringFeeStructureParam": "extra_recurring_fee_structure",
    "ExtraRecurringPlanFee": "extra_recurring_plan_fee",
    "ExtraRecurringPlanFeeParam": "extra_recurring_plan_fee",
    "ExtraRecurringPricing": "extra_recurring_pricing",
    "ExtraRecurringPricingParam": "extra_recurring_pricing",
    "Feature": "feature",
    "FeatureId": "feature_id",
    "FeatureKind": "feature_kind",
    "FeatureKindLiteral": "feature_kind",
    "FeatureLimitSpec": "feature_limit_spec",
    "FeatureLimitSpecParam": "feature_limit_spec",
    "FeatureListResponse": "feature_list_response",
    "FeaturePolicy": "feature_policy",
    "FeaturePolicyParam": "feature_policy",
    "FeatureRef": "feature_ref",
    "FeatureScope": "feature_scope",
    "FeatureScopeLiteral": "feature_scope",
    "FeatureStatus": "feature_status",
    "FeatureStatusLiteral": "feature_status",
    "FeatureType": "feature_type",
    "FeatureTypeParam": "feature_type",
    "FeatureValueSpec": "feature_value_spec",
    "FeatureValueSpecParam": "feature_value_spec",
    "FeatureValueType": "feature_value_type",
    "FeatureValueTypeLiteral": "feature_value_type",
    "Fee": "fee",
    "FeeParam": "fee",
    "FeeCreditUnit": "fee_credit_unit",
    "FixedDiscount": "fixed_discount",
    "FixedDiscountParam": "fixed_discount",
    "FixedWindowResetPeriod": "fixed_window_reset_period",
    "FixedWindowResetPeriodParam": "fixed_window_reset_period",
    "GetCheckoutSessionResponse": "get_checkout_session_response",
    "GroupedUsage": "grouped_usage",
    "IngestEventsRequest": "ingest_events_request",
    "IngestEventsRequestParam": "ingest_events_request",
    "IngestEventsResponse": "ingest_events_response",
    "IngestFailure": "ingest_failure",
    "IntrospectionRequest": "introspection_request",
    "IntrospectionRequestParam": "introspection_request",
    "Invoice": "invoice",
    "InvoiceCustomPropertiesRequest": "invoice_custom_properties_request",
    "InvoiceCustomPropertiesRequestParam": "invoice_custom_properties_request",
    "InvoiceDocumentsEvent": "invoice_documents_event",
    "InvoiceDocumentsEventData": "invoice_documents_event_data",
    "InvoiceEvent": "invoice_event",
    "InvoiceEventData": "invoice_event_data",
    "InvoiceId": "invoice_id",
    "InvoiceLineCreditUnit": "invoice_line_credit_unit",
    "InvoiceLineItem": "invoice_line_item",
    "InvoiceLineUsageBreakdown": "invoice_line_usage_breakdown",
    "InvoiceLineUsageBreakdownItem": "invoice_line_usage_breakdown_item",
    "InvoiceListResponse": "invoice_list_response",
    "InvoicePaymentStatus": "invoice_payment_status",
    "InvoicePaymentStatusLiteral": "invoice_payment_status",
    "InvoiceStatus": "invoice_status",
    "InvoiceStatusLiteral": "invoice_status",
    "InvoiceType": "invoice_type",
    "InvoiceTypeLiteral": "invoice_type",
    "InvoicingEntityId": "invoicing_entity_id",
    "IssueLicenseRequest": "issue_license_request",
    "IssueLicenseRequestParam": "issue_license_request",
    "IssueLicenseResponse": "issue_license_response",
    "IssueOfflineLicenseRequest": "issue_offline_license_request",
    "IssueOfflineLicenseRequestParam": "issue_offline_license_request",
    "JsonConfigValue": "json_config_value",
    "JsonConfigValueParam": "json_config_value",
    "LedgerEntry": "ledger_entry",
    "LedgerEntryId": "ledger_entry_id",
    "LedgerEntryType": "ledger_entry_type",
    "LedgerEntryTypeLiteral": "ledger_entry_type",
    "LedgerListResponse": "ledger_list_response",
    "LevelExplain": "level_explain",
    "License": "license",
    "LicenseActivationCode": "license_activation_code",
    "LicenseId": "license_id",
    "LicenseListResponse": "license_list_response",
    "LicenseSigningKey": "license_signing_key",
    "LicenseSigningKeyStatus": "license_signing_key_status",
    "LicenseSigningKeyStatusLiteral": "license_signing_key_status",
    "LicenseSigningKeysResponse": "license_signing_keys_response",
    "LicenseStatus": "license_status",
    "LicenseStatusLiteral": "license_status",
    "LicensingEndpoints": "licensing_endpoints",
    "LimitCountedBy": "limit_counted_by",
    "LimitCountedByLiteral": "limit_counted_by",
    "LinkedSegmentationMatrix": "linked_segmentation_matrix",
    "LinkedSegmentationMatrixParam": "linked_segmentation_matrix",
    "ListCheckoutSessionsResponse": "list_checkout_sessions_response",
    "ListCustomerUsageCostsGranularity": "list_customer_usage_costs_granularity",
    "ListCustomerUsageCostsGranularityLiteral": "list_customer_usage_costs_granularity",
    "ListSubscriptionUsageCostsGranularity": "list_subscription_usage_costs_granularity",
    "ListSubscriptionUsageCostsGranularityLiteral": "list_subscription_usage_costs_granularity",
    "MatrixDimension": "matrix_dimension",
    "MatrixDimensionParam": "matrix_dimension",
    "MatrixPlanPricing": "matrix_plan_pricing",
    "MatrixPlanPricingParam": "matrix_plan_pricing",
    "MatrixPricing": "matrix_pricing",
    "MatrixPricingParam": "matrix_pricing",
    "MatrixRow": "matrix_row",
    "MatrixRowParam": "matrix_row",
    "MeteredEffectiveEntitlementValue": "metered_effective_entitlement_value",
    "MeteredEntitlementSpec": "metered_entitlement_spec",
    "MeteredEntitlementUsage": "metered_entitlement_usage",
    "MeteredEntitlementValue": "metered_entitlement_value",
    "MeteredEntitlementValueParam": "metered_entitlement_value",
    "MeteredFeatureType": "metered_feature_type",
    "MeteredFeatureTypeParam": "metered_feature_type",
    "MeteredResolvedEntitlementValue": "metered_resolved_entitlement_value",
    "Metric": "metric",
    "MetricDimension": "metric_dimension",
    "MetricDimensionParam": "metric_dimension",
    "MetricEvent": "metric_event",
    "MetricEventData": "metric_event_data",
    "MetricFilter": "metric_filter",
    "MetricFilterParam": "metric_filter",
    "MetricFilterOperator": "metric_filter_operator",
    "MetricFilterOperatorLiteral": "metric_filter_operator",
    "MetricListResponse": "metric_list_response",
    "MetricSegmentationMatrix": "metric_segmentation_matrix",
    "MetricSummary": "metric_summary",
    "MetricUsage": "metric_usage",
    "MinimumCommitment": "minimum_commitment",
    "MinimumCommitmentParam": "minimum_commitment",
    "MinimumCommitmentInput": "minimum_commitment_input",
    "MinimumCommitmentInputParam": "minimum_commitment_input",
    "MinimumCommitmentInputScope": "minimum_commitment_input_scope",
    "MinimumCommitmentInputScopeParam": "minimum_commitment_input_scope",
    "MinimumCommitmentScope": "minimum_commitment_scope",
    "MinimumCommitmentScopeParam": "minimum_commitment_scope",
    "NeverResetPeriod": "never_reset_period",
    "NeverResetPeriodParam": "never_reset_period",
    "NewProductRef": "new_product_ref",
    "NewProductRefParam": "new_product_ref",
    "NotEntitledEffectiveEntitlementValue": "not_entitled_effective_entitlement_value",
    "NumberConfigValue": "number_config_value",
    "NumberConfigValueParam": "number_config_value",
    "OAuthApp": "o_auth_app",
    "OAuthAppId": "o_auth_app_id",
    "OAuthAppWithSecret": "o_auth_app_with_secret",
    "OAuthAppsResponse": "o_auth_apps_response",
    "OAuthErrorCode": "o_auth_error_code",
    "OAuthErrorCodeLiteral": "o_auth_error_code",
    "OAuthErrorResponse": "o_auth_error_response",
    "OfferApplicationSource": "offer_application_source",
    "OfferApplicationSourceLiteral": "offer_application_source",
    "OfferAppliedEventData": "offer_applied_event_data",
    "OfferAppliedWebhookEvent": "offer_applied_webhook_event",
    "OfferGrantEndReason": "offer_grant_end_reason",
    "OfferGrantEndReasonLiteral": "offer_grant_end_reason",
    "OfferGrantEndedEventData": "offer_grant_ended_event_data",
    "OfferGrantEndedWebhookEvent": "offer_grant_ended_webhook_event",
    "OfferGrantId": "offer_grant_id",
    "OfferGrantType": "offer_grant_type",
    "OfferGrantTypeLiteral": "offer_grant_type",
    "OfferId": "offer_id",
    "OfflineLicense": "offline_license",
    "OnboardingLinkResponse": "onboarding_link_response",
    "OnboardingMode": "onboarding_mode",
    "OnboardingModeLiteral": "onboarding_mode",
    "OneTimeFee": "one_time_fee",
    "OneTimeFeeStructure": "one_time_fee_structure",
    "OneTimeFeeStructureParam": "one_time_fee_structure",
    "OneTimePlanFee": "one_time_plan_fee",
    "OneTimePlanFeeParam": "one_time_plan_fee",
    "OneTimePricing": "one_time_pricing",
    "OneTimePricingParam": "one_time_pricing",
    "OnlineMethodConfig": "online_method_config",
    "OnlineMethodConfigParam": "online_method_config",
    "OnlineMethodsConfig": "online_methods_config",
    "OnlineMethodsConfigParam": "online_methods_config",
    "OnlinePaymentMethodConfig": "online_payment_method_config",
    "OnlinePaymentMethodConfigParam": "online_payment_method_config",
    "OrganizationId": "organization_id",
    "PackagePlanPricing": "package_plan_pricing",
    "PackagePlanPricingParam": "package_plan_pricing",
    "PackagePricing": "package_pricing",
    "PackagePricingParam": "package_pricing",
    "PaginationResponse": "pagination_response",
    "PatchPlanRequest": "patch_plan_request",
    "PatchPlanRequestParam": "patch_plan_request",
    "PatchWalletRequest": "patch_wallet_request",
    "PatchWalletRequestParam": "patch_wallet_request",
    "PaymentEvent": "payment_event",
    "PaymentMethodInfo": "payment_method_info",
    "PaymentMethodTypeEnum": "payment_method_type_enum",
    "PaymentMethodTypeEnumLiteral": "payment_method_type_enum",
    "PaymentMethodsConfig": "payment_methods_config",
    "PaymentMethodsConfigParam": "payment_methods_config",
    "PaymentStatusEnum": "payment_status_enum",
    "PaymentStatusEnumLiteral": "payment_status_enum",
    "PaymentTransactionId": "payment_transaction_id",
    "PaymentTypeEnum": "payment_type_enum",
    "PaymentTypeEnumLiteral": "payment_type_enum",
    "PendingScheduledEvent": "pending_scheduled_event",
    "PerUnitPlanPricing": "per_unit_plan_pricing",
    "PerUnitPlanPricingParam": "per_unit_plan_pricing",
    "PerUnitPricing": "per_unit_pricing",
    "PerUnitPricingParam": "per_unit_pricing",
    "PercentageDiscount": "percentage_discount",
    "PercentageDiscountParam": "percentage_discount",
    "PercentagePricing": "percentage_pricing",
    "PercentagePricingParam": "percentage_pricing",
    "Plan": "plan",
    "PlanAddOnInput": "plan_add_on_input",
    "PlanAddOnInputParam": "plan_add_on_input",
    "PlanEvent": "plan_event",
    "PlanEventData": "plan_event_data",
    "PlanFeeCreditUnit": "plan_fee_credit_unit",
    "PlanFeeCreditUnitParam": "plan_fee_credit_unit",
    "PlanId": "plan_id",
    "PlanListResponse": "plan_list_response",
    "PlanOption": "plan_option",
    "PlanOptionId": "plan_option_id",
    "PlanStatusEnum": "plan_status_enum",
    "PlanStatusEnumLiteral": "plan_status_enum",
    "PlanTypeEnum": "plan_type_enum",
    "PlanTypeEnumLiteral": "plan_type_enum",
    "PlanUsagePricingModel": "plan_usage_pricing_model",
    "PlanUsagePricingModelParam": "plan_usage_pricing_model",
    "PlanUsagePricingModelDynamic": "plan_usage_pricing_model_dynamic",
    "PlanUsagePricingModelDynamicParam": "plan_usage_pricing_model_dynamic",
    "PlanVersionId": "plan_version_id",
    "PlanVersionListResponse": "plan_version_list_response",
    "PlanVersionSummary": "plan_version_summary",
    "PolicyAtLimit": "policy_at_limit",
    "PolicyAtLimitLiteral": "policy_at_limit",
    "PolicyPeriod": "policy_period",
    "PolicyPeriodParam": "policy_period",
    "PolicyResets": "policy_resets",
    "PolicyResetsLiteral": "policy_resets",
    "PriceChangeEventData": "price_change_event_data",
    "PriceChangeLine": "price_change_line",
    "PriceChangeWebhookEvent": "price_change_webhook_event",
    "PriceComponent": "price_component",
    "PriceComponentId": "price_component_id",
    "PriceComponentInput": "price_component_input",
    "PriceComponentInputParam": "price_component_input",
    "PriceEntry": "price_entry",
    "PriceEntryParam": "price_entry",
    "PriceId": "price_id",
    "PriceInput": "price_input",
    "PriceInputParam": "price_input",
    "PriceLineChange": "price_line_change",
    "PriceLineChangeLiteral": "price_line_change",
    "Pricing": "pricing",
    "PricingParam": "pricing",
    "Product": "product",
    "ProductEvent": "product_event",
    "ProductEventData": "product_event_data",
    "ProductFamily": "product_family",
    "ProductFamilyCreateRequest": "product_family_create_request",
    "ProductFamilyCreateRequestParam": "product_family_create_request",
    "ProductFamilyId": "product_family_id",
    "ProductFamilyListResponse": "product_family_list_response",
    "ProductFeeStructure": "product_fee_structure",
    "ProductFeeStructureParam": "product_fee_structure",
    "ProductFeeTypeEnum": "product_fee_type_enum",
    "ProductFeeTypeEnumLiteral": "product_fee_type_enum",
    "ProductId": "product_id",
    "ProductListResponse": "product_list_response",
    "ProductRef": "product_ref",
    "ProductRefParam": "product_ref",
    "ProductsScope": "products_scope",
    "ProductsScopeParam": "products_scope",
    "PropertyConfig": "property_config",
    "PropertyConfigParam": "property_config",
    "QuoteEvent": "quote_event",
    "QuoteEventData": "quote_event_data",
    "QuoteId": "quote_id",
    "RateCardPlanPricing": "rate_card_plan_pricing",
    "RateCardPlanPricingParam": "rate_card_plan_pricing",
    "RateCardPricing": "rate_card_pricing",
    "RateCardPricingParam": "rate_card_pricing",
    "RateCardUnmatched": "rate_card_unmatched",
    "RateCardUnmatchedLiteral": "rate_card_unmatched",
    "RateFee": "rate_fee",
    "RateFeeStructure": "rate_fee_structure",
    "RateFeeStructureParam": "rate_fee_structure",
    "RatePlanFee": "rate_plan_fee",
    "RatePlanFeeParam": "rate_plan_fee",
    "RatePricing": "rate_pricing",
    "RatePricingParam": "rate_pricing",
    "RecordInvoicePaymentRequest": "record_invoice_payment_request",
    "RecordInvoicePaymentRequestParam": "record_invoice_payment_request",
    "RecurringFee": "recurring_fee",
    "RefundEventData": "refund_event_data",
    "RefundMode": "refund_mode",
    "RefundModeLiteral": "refund_mode",
    "RenewalMode": "renewal_mode",
    "RenewalModeLiteral": "renewal_mode",
    "RenewalSource": "renewal_source",
    "RenewalSourceLiteral": "renewal_source",
    "RenewalUpcomingEventData": "renewal_upcoming_event_data",
    "RenewalUpcomingWebhookEvent": "renewal_upcoming_webhook_event",
    "ReplacePlanRequest": "replace_plan_request",
    "ReplacePlanRequestParam": "replace_plan_request",
    "ResetPeriod": "reset_period",
    "ResetPeriodParam": "reset_period",
    "ResolvedEntitlement": "resolved_entitlement",
    "ResolvedEntitlementListResponse": "resolved_entitlement_list_response",
    "ResolvedEntitlementValue": "resolved_entitlement_value",
    "ResourceId": "resource_id",
    "ResourceTypeId": "resource_type_id",
    "RestErrorResponse": "rest_error_response",
    "RetentionContactRequestEventData": "retention_contact_request_event_data",
    "RetentionContactRequestWebhookEvent": "retention_contact_request_webhook_event",
    "RetentionOfferKind": "retention_offer_kind",
    "RetentionOfferKindLiteral": "retention_offer_kind",
    "RetentionOutcome": "retention_outcome",
    "RetentionOutcomeLiteral": "retention_outcome",
    "RetentionSessionEventData": "retention_session_event_data",
    "RetentionSessionId": "retention_session_id",
    "RetentionSessionWebhookEvent": "retention_session_webhook_event",
    "ReversalKind": "reversal_kind",
    "ReversalKindLiteral": "reversal_kind",
    "ReverseInvoicePaymentRequest": "reverse_invoice_payment_request",
    "ReverseInvoicePaymentRequestParam": "reverse_invoice_payment_request",
    "RevocationRequest": "revocation_request",
    "RevocationRequestParam": "revocation_request",
    "RevokeLicenseRequest": "revoke_license_request",
    "RevokeLicenseRequestParam": "revoke_license_request",
    "RolloutId": "rollout_id",
    "RotatedSecret": "rotated_secret",
    "ScheduledEventId": "scheduled_event_id",
    "ScheduledEventType": "scheduled_event_type",
    "ScheduledEventTypeLiteral": "scheduled_event_type",
    "SelectOption": "select_option",
    "SelectOptionParam": "select_option",
    "ShippingAddress": "shipping_address",
    "ShippingAddressParam": "shipping_address",
    "SlidingWindowResetPeriod": "sliding_window_reset_period",
    "SlidingWindowResetPeriodParam": "sliding_window_reset_period",
    "SlotDowngradePolicyEnum": "slot_downgrade_policy_enum",
    "SlotDowngradePolicyEnumLiteral": "slot_downgrade_policy_enum",
    "SlotFee": "slot_fee",
    "SlotFeeStructure": "slot_fee_structure",
    "SlotFeeStructureParam": "slot_fee_structure",
    "SlotPlanFee": "slot_plan_fee",
    "SlotPlanFeeParam": "slot_plan_fee",
    "SlotPricing": "slot_pricing",
    "SlotPricingParam": "slot_pricing",
    "SlotUpgradePolicyEnum": "slot_upgrade_policy_enum",
    "SlotUpgradePolicyEnumLiteral": "slot_upgrade_policy_enum",
    "SnapshotEntitlement": "snapshot_entitlement",
    "SnapshotLevel": "snapshot_level",
    "SpendLimitAlertEventData": "spend_limit_alert_event_data",
    "SpendLimitAlertWebhookEvent": "spend_limit_alert_webhook_event",
    "SpendLimitId": "spend_limit_id",
    "SubLineItem": "sub_line_item",
    "Subscription": "subscription",
    "SubscriptionActivationConditionEnum": "subscription_activation_condition_enum",
    "SubscriptionActivationConditionEnumLiteral": "subscription_activation_condition_enum",
    "SubscriptionAddOn": "subscription_add_on",
    "SubscriptionAddOnCustomization": "subscription_add_on_customization",
    "SubscriptionAddOnCustomizationParam": "subscription_add_on_customization",
    "SubscriptionAddOnId": "subscription_add_on_id",
    "SubscriptionAddOnParameterization": "subscription_add_on_parameterization",
    "SubscriptionAddOnParameterizationParam": "subscription_add_on_parameterization",
    "SubscriptionAddOnPriceOverride": "subscription_add_on_price_override",
    "SubscriptionAddOnPriceOverrideParam": "subscription_add_on_price_override",
    "SubscriptionComponent": "subscription_component",
    "SubscriptionCoupon": "subscription_coupon",
    "SubscriptionCreateRequest": "subscription_create_request",
    "SubscriptionCreateRequestParam": "subscription_create_request",
    "SubscriptionCredit": "subscription_credit",
    "SubscriptionDetails": "subscription_details",
    "SubscriptionEvent": "subscription_event",
    "SubscriptionEventData": "subscription_event_data",
    "SubscriptionFee": "subscription_fee",
    "SubscriptionFeeBillingPeriodEnum": "subscription_fee_billing_period_enum",
    "SubscriptionFeeBillingPeriodEnumLiteral": "subscription_fee_billing_period_enum",
    "SubscriptionGrant": "subscription_grant",
    "SubscriptionId": "subscription_id",
    "SubscriptionListResponse": "subscription_list_response",
    "SubscriptionOrigin": "subscription_origin",
    "SubscriptionOriginLiteral": "subscription_origin",
    "SubscriptionStatusEnum": "subscription_status_enum",
    "SubscriptionStatusEnumLiteral": "subscription_status_enum",
    "SubscriptionUpdateRequest": "subscription_update_request",
    "SubscriptionUpdateRequestParam": "subscription_update_request",
    "SubscriptionUpdateResponse": "subscription_update_response",
    "SubscriptionUpdateType": "subscription_update_type",
    "SubscriptionUpdateTypeLiteral": "subscription_update_type",
    "TaxBreakdownItem": "tax_breakdown_item",
    "TaxExemptionType": "tax_exemption_type",
    "TaxExemptionTypeLiteral": "tax_exemption_type",
    "TenantId": "tenant_id",
    "TermRate": "term_rate",
    "TermRateParam": "term_rate",
    "TextConfigValue": "text_config_value",
    "TextConfigValueParam": "text_config_value",
    "TierRow": "tier_row",
    "TierRowParam": "tier_row",
    "TieredPlanPricing": "tiered_plan_pricing",
    "TieredPlanPricingParam": "tiered_plan_pricing",
    "TieredPricing": "tiered_pricing",
    "TieredPricingParam": "tiered_pricing",
    "TokenIntrospectionResponse": "token_introspection_response",
    "TokenRequest": "token_request",
    "TokenRequestParam": "token_request",
    "TokenResponse": "token_response",
    "TopUpCollection": "top_up_collection",
    "TopUpCollectionLiteral": "top_up_collection",
    "TopUpResponse": "top_up_response",
    "TopUpStatus": "top_up_status",
    "TopUpStatusLiteral": "top_up_status",
    "Transaction": "transaction",
    "TrialConfig": "trial_config",
    "TrialConfigParam": "trial_config",
    "TrialEndOutcome": "trial_end_outcome",
    "TrialEndOutcomeLiteral": "trial_end_outcome",
    "TrialEndedEventData": "trial_ended_event_data",
    "TrialEndedWebhookEvent": "trial_ended_webhook_event",
    "TrialEndingEventData": "trial_ending_event_data",
    "TrialEndingWebhookEvent": "trial_ending_webhook_event",
    "UnattributedMetricUsage": "unattributed_metric_usage",
    "UnattributedUsageResponse": "unattributed_usage_response",
    "UnitConversion": "unit_conversion",
    "UnitConversionParam": "unit_conversion",
    "UnitConversionRoundingEnum": "unit_conversion_rounding_enum",
    "UnitConversionRoundingEnumLiteral": "unit_conversion_rounding_enum",
    "UpdateAddOnRequest": "update_add_on_request",
    "UpdateAddOnRequestParam": "update_add_on_request",
    "UpdateCouponRequest": "update_coupon_request",
    "UpdateCouponRequestParam": "update_coupon_request",
    "UpdateEntitlementRequest": "update_entitlement_request",
    "UpdateEntitlementRequestParam": "update_entitlement_request",
    "UpdateFeatureRequest": "update_feature_request",
    "UpdateFeatureRequestParam": "update_feature_request",
    "UpdateMetricRequest": "update_metric_request",
    "UpdateMetricRequestParam": "update_metric_request",
    "UpdateProductRequest": "update_product_request",
    "UpdateProductRequestParam": "update_product_request",
    "UpdateWebhookEndpointRequest": "update_webhook_endpoint_request",
    "UpdateWebhookEndpointRequestParam": "update_webhook_endpoint_request",
    "UsageAtZero": "usage_at_zero",
    "UsageAtZeroLiteral": "usage_at_zero",
    "UsageCost": "usage_cost",
    "UsageCostListResponse": "usage_cost_list_response",
    "UsageCostRow": "usage_cost_row",
    "UsageCostUnit": "usage_cost_unit",
    "UsageCostUnitLiteral": "usage_cost_unit",
    "UsageEvent": "usage_event",
    "UsageEventListResponse": "usage_event_list_response",
    "UsageFee": "usage_fee",
    "UsageFeeStructure": "usage_fee_structure",
    "UsageFeeStructureParam": "usage_fee_structure",
    "UsageFilter": "usage_filter",
    "UsageFilterParam": "usage_filter",
    "UsageLimitId": "usage_limit_id",
    "UsageModelEnum": "usage_model_enum",
    "UsageModelEnumLiteral": "usage_model_enum",
    "UsagePlanFee": "usage_plan_fee",
    "UsagePlanFeeParam": "usage_plan_fee",
    "UsagePricing": "usage_pricing",
    "UsagePricingParam": "usage_pricing",
    "UsagePricingModel": "usage_pricing_model",
    "UsagePricingModelParam": "usage_pricing_model",
    "UsagePricingModelDynamic": "usage_pricing_model_dynamic",
    "UsagePricingModelDynamicParam": "usage_pricing_model_dynamic",
    "UsageResponse": "usage_response",
    "UsageSource": "usage_source",
    "UsageSourceLiteral": "usage_source",
    "VoidEventRequest": "void_event_request",
    "VoidEventRequestParam": "void_event_request",
    "VolumePlanPricing": "volume_plan_pricing",
    "VolumePlanPricingParam": "volume_plan_pricing",
    "VolumePricing": "volume_pricing",
    "VolumePricingParam": "volume_pricing",
    "Wallet": "wallet",
    "WalletBalanceLowEvent": "wallet_balance_low_event",
    "WalletBalanceLowEventData": "wallet_balance_low_event_data",
    "WalletCheck": "wallet_check",
    "WalletCreditRecoveredEvent": "wallet_credit_recovered_event",
    "WalletCreditRecoveredEventData": "wallet_credit_recovered_event_data",
    "WalletCreditUnrecoveredEvent": "wallet_credit_unrecovered_event",
    "WalletCreditUnrecoveredEventData": "wallet_credit_unrecovered_event_data",
    "WalletDebitedEvent": "wallet_debited_event",
    "WalletDebitedEventData": "wallet_debited_event_data",
    "WalletDepletedEvent": "wallet_depleted_event",
    "WalletDepletedEventData": "wallet_depleted_event_data",
    "WalletFundedEvent": "wallet_funded_event",
    "WalletFundedEventData": "wallet_funded_event_data",
    "WalletListResponse": "wallet_list_response",
    "WalletRecoveredEvent": "wallet_recovered_event",
    "WalletRecoveredEventData": "wallet_recovered_event_data",
    "WebhookDelivery": "webhook_delivery",
    "WebhookDeliveryId": "webhook_delivery_id",
    "WebhookDeliveryListResponse": "webhook_delivery_list_response",
    "WebhookDeliveryStatus": "webhook_delivery_status",
    "WebhookDeliveryStatusLiteral": "webhook_delivery_status",
    "WebhookEndpoint": "webhook_endpoint",
    "WebhookEndpointDisabledReason": "webhook_endpoint_disabled_reason",
    "WebhookEndpointDisabledReasonLiteral": "webhook_endpoint_disabled_reason",
    "WebhookEndpointId": "webhook_endpoint_id",
    "WebhookEndpointListResponse": "webhook_endpoint_list_response",
    "WebhookEndpointSecret": "webhook_endpoint_secret",
    "WebhookHeader": "webhook_header",
    "WebhookHeaderInput": "webhook_header_input",
    "WebhookHeaderInputParam": "webhook_header_input",
    "WebhookOutSpendLimitAction": "webhook_out_spend_limit_action",
    "WebhookOutSpendLimitActionLiteral": "webhook_out_spend_limit_action",
    "WebhookOutSpendLimitSetBy": "webhook_out_spend_limit_set_by",
    "WebhookOutSpendLimitSetByLiteral": "webhook_out_spend_limit_set_by",
}


def __getattr__(name: _builtins.str) -> _t.Any:
    module = _MODULES.get(name)
    if module is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    value = _builtins.getattr(_importlib.import_module(f".{module}", __name__), name)
    _builtins.globals()[name] = value
    return value


def __dir__() -> _builtins.list[_builtins.str]:
    return _builtins.sorted({*_builtins.globals(), *_MODULES})


__all__ = [
    "UNSET",
    "Unset",
    "UnknownVariant",
    "Actor",
    "ActorType",
    "ActorTypeLiteral",
    "AddOn",
    "AddOnEvent",
    "AddOnEventData",
    "AddOnId",
    "AddOnListResponse",
    "Address",
    "AddressParam",
    "AlertId",
    "AlertTriggeredEventData",
    "AlertTriggeredWebhookEvent",
    "AllComponentsScope",
    "AllComponentsScopeParam",
    "AmendEventRequest",
    "AmendEventRequestParam",
    "AppCountExplain",
    "AppCountedEffectiveEntitlementValue",
    "AppliedCoupon",
    "AppliedCouponDetailed",
    "AppliedCouponId",
    "AttributedTo",
    "AttributedToParam",
    "AttributedToCustomerVariant",
    "AttributedToCustomerVariantParam",
    "AttributedToTypeVariant",
    "AttributedToTypeVariantParam",
    "AutoTopUp",
    "AutoTopUpCapReachedEvent",
    "AutoTopUpCapReachedEventData",
    "AutoTopUpConsentChangedEvent",
    "AutoTopUpConsentChangedEventData",
    "AutoTopUpEvent",
    "AutoTopUpEventData",
    "AutoTopUpMethod",
    "AutoTopUpMethodLiteral",
    "AutoTopUpStatus",
    "AutoTopUpStatusLiteral",
    "AutoTopUpWriteRequest",
    "AutoTopUpWriteRequestParam",
    "AvailableParameters",
    "BankAccountId",
    "BankTransferPaymentMethodConfig",
    "BankTransferPaymentMethodConfigParam",
    "BatchJobChunkId",
    "BatchJobDetailResponse",
    "BatchJobFailuresResponse",
    "BatchJobId",
    "BatchJobItemFailureResponse",
    "BatchJobListResponse",
    "BatchJobResponse",
    "BatchJobStatus",
    "BatchJobStatusLiteral",
    "BatchJobType",
    "BatchJobTypeLiteral",
    "BillableMetricId",
    "BillingConfig",
    "BillingConfigParam",
    "BillingCycleResetPeriod",
    "BillingCycleResetPeriodParam",
    "BillingMetricAggregateEnum",
    "BillingMetricAggregateEnumLiteral",
    "BillingPeriodEnum",
    "BillingPeriodEnumLiteral",
    "BillingType",
    "BillingTypeLiteral",
    "BillingTypeEnum",
    "BillingTypeEnumLiteral",
    "BooleanConfigValue",
    "BooleanConfigValueParam",
    "BooleanEffectiveEntitlementValue",
    "BooleanEntitlementValue",
    "BooleanEntitlementValueParam",
    "BooleanFeatureType",
    "BooleanFeatureTypeParam",
    "BooleanResolvedEntitlementValue",
    "CalendarResetPeriod",
    "CalendarResetPeriodParam",
    "CalendarUnit",
    "CalendarUnitLiteral",
    "CancelCheckoutSessionResponse",
    "CancelSubscriptionRequest",
    "CancelSubscriptionRequestParam",
    "CancelSubscriptionResponse",
    "CapacityFee",
    "CapacityFeeStructure",
    "CapacityFeeStructureParam",
    "CapacityPlanFee",
    "CapacityPlanFeeParam",
    "CapacityPricing",
    "CapacityPricingParam",
    "CapacityThreshold",
    "CapacityThresholdParam",
    "CheckoutPaymentKeptAsCreditEvent",
    "CheckoutPaymentKeptAsCreditEventData",
    "CheckoutSession",
    "CheckoutSessionId",
    "CheckoutSessionStatus",
    "CheckoutSessionStatusLiteral",
    "CheckoutType",
    "CheckoutTypeLiteral",
    "ComponentOverride",
    "ComponentOverrideParam",
    "ComponentParameterization",
    "ComponentParameterizationParam",
    "ComponentParameters",
    "ComponentParametersParam",
    "ComponentsScope",
    "ComponentsScopeParam",
    "ConfigEffectiveEntitlementValue",
    "ConfigEntitlementValue",
    "ConfigEntitlementValueParam",
    "ConfigFeatureType",
    "ConfigFeatureTypeParam",
    "ConfigResolvedEntitlementValue",
    "ConfigValue",
    "ConfigValueParam",
    "ConfigValueType",
    "ConfigValueTypeLiteral",
    "ConnectedAccount",
    "ConnectedAccountId",
    "ConnectedAccountsResponse",
    "ConnectionStatus",
    "ConnectionStatusLiteral",
    "ConnectionType",
    "ConnectionTypeLiteral",
    "CountryCode",
    "Coupon",
    "CouponCreditScope",
    "CouponCreditScopeLiteral",
    "CouponDiscount",
    "CouponDiscountParam",
    "CouponEvent",
    "CouponEventData",
    "CouponFilter",
    "CouponFilterLiteral",
    "CouponId",
    "CouponLineItem",
    "CouponListResponse",
    "CreateAddOnRequest",
    "CreateAddOnRequestParam",
    "CreateCheckoutSessionRequest",
    "CreateCheckoutSessionRequestParam",
    "CreateCheckoutSessionResponse",
    "CreateConnectedAccountRequest",
    "CreateConnectedAccountRequestParam",
    "CreateConnectedAccountResponse",
    "CreateCouponRequest",
    "CreateCouponRequestParam",
    "CreateCreditGrantRequest",
    "CreateCreditGrantRequestParam",
    "CreateEntitlementsRequest",
    "CreateEntitlementsRequestParam",
    "CreateFeatureRequest",
    "CreateFeatureRequestParam",
    "CreateMetricRequest",
    "CreateMetricRequestParam",
    "CreateOAuthAppRequest",
    "CreateOAuthAppRequestParam",
    "CreateOnboardingLinkRequest",
    "CreateOnboardingLinkRequestParam",
    "CreatePlanRequest",
    "CreatePlanRequestParam",
    "CreateProductRequest",
    "CreateProductRequestParam",
    "CreateSubscriptionAddOn",
    "CreateSubscriptionAddOnParam",
    "CreateSubscriptionComponents",
    "CreateSubscriptionComponentsParam",
    "CreateTopUpRequest",
    "CreateTopUpRequestParam",
    "CreateWebhookEndpointRequest",
    "CreateWebhookEndpointRequestParam",
    "CreatedWebhookEndpoint",
    "CreditAppliesTo",
    "CreditAppliesToLiteral",
    "CreditBalanceEffectiveEntitlementValue",
    "CreditBalanceExplain",
    "CreditCap",
    "CreditCapParam",
    "CreditCaps",
    "CreditCapsParam",
    "CreditCost",
    "CreditCostRequest",
    "CreditCostRequestParam",
    "CreditDiscount",
    "CreditDiscountParam",
    "CreditExhaustedRule",
    "CreditExhaustedRuleParam",
    "CreditExhaustedRuleInvoice",
    "CreditExhaustedRuleInvoiceParam",
    "CreditExhaustedRulePause",
    "CreditExhaustedRulePauseParam",
    "CreditExpiryUnit",
    "CreditExpiryUnitLiteral",
    "CreditFee",
    "CreditFeeStructure",
    "CreditFeeStructureParam",
    "CreditGrant",
    "CreditGrantExpiredEvent",
    "CreditGrantExpiredEventData",
    "CreditGrantId",
    "CreditGrantKind",
    "CreditGrantKindLiteral",
    "CreditGrantLapseReason",
    "CreditGrantLapseReasonLiteral",
    "CreditGrantListResponse",
    "CreditGrantSource",
    "CreditGrantSourceLiteral",
    "CreditGrantStatus",
    "CreditGrantStatusLiteral",
    "CreditGrantType",
    "CreditGrantTypeLiteral",
    "CreditGrantUpdatedEvent",
    "CreditGrantUpdatedEventData",
    "CreditNote",
    "CreditNoteCustomPropertiesRequest",
    "CreditNoteCustomPropertiesRequestParam",
    "CreditNoteEvent",
    "CreditNoteEventData",
    "CreditNoteId",
    "CreditNoteListResponse",
    "CreditNoteStatus",
    "CreditNoteStatusLiteral",
    "CreditPackExpiry",
    "CreditPackExpiryParam",
    "CreditPackRollover",
    "CreditPackRolloverParam",
    "CreditPackUnit",
    "CreditPlanFee",
    "CreditPlanFeeParam",
    "CreditType",
    "CreditTypeLiteral",
    "CreditUnit",
    "CreditUnitCreateRequest",
    "CreditUnitCreateRequestParam",
    "CreditUnitListResponse",
    "CreditUnitPrice",
    "CreditUnitPriceListResponse",
    "CreditUnitPriceSetRequest",
    "CreditUnitPriceSetRequestParam",
    "CreditUnitUpdateRequest",
    "CreditUnitUpdateRequestParam",
    "Currency",
    "CurrencyLiteral",
    "CustomPropertyDefinition",
    "CustomPropertyDefinitionCreateRequest",
    "CustomPropertyDefinitionCreateRequestParam",
    "CustomPropertyDefinitionId",
    "CustomPropertyDefinitionListResponse",
    "CustomPropertyDefinitionUpdateRequest",
    "CustomPropertyDefinitionUpdateRequestParam",
    "CustomPropertyEntityType",
    "CustomPropertyEntityTypeLiteral",
    "CustomPropertyType",
    "CustomPropertyTypeLiteral",
    "CustomTaxRate",
    "CustomTaxRateParam",
    "Customer",
    "CustomerCreateRequest",
    "CustomerCreateRequestParam",
    "CustomerDetails",
    "CustomerEvent",
    "CustomerEventData",
    "CustomerId",
    "CustomerListResponse",
    "CustomerPatchRequest",
    "CustomerPatchRequestParam",
    "CustomerPaymentMethodId",
    "CustomerPortalScope",
    "CustomerPortalScopeLiteral",
    "CustomerPortalTokenRequest",
    "CustomerPortalTokenRequestParam",
    "CustomerPortalTokenResponse",
    "CustomerSignalEventData",
    "CustomerSignalWebhookEvent",
    "CustomerType",
    "CustomerTypeLiteral",
    "CustomerUpdateRequest",
    "CustomerUpdateRequestParam",
    "DecidingCandidate",
    "DeclineKind",
    "DeclineKindLiteral",
    "DimensionRate",
    "DimensionRateParam",
    "DimensionRatesPlanPricing",
    "DimensionRatesPlanPricingParam",
    "DiscardReason",
    "DiscardReasonLiteral",
    "DoubleSegmentationMatrix",
    "DoubleSegmentationMatrixParam",
    "EInvoicingFinding",
    "EInvoicingStatus",
    "EInvoicingStatusLiteral",
    "EffectiveEntitlement",
    "EffectiveEntitlementListResponse",
    "EffectiveEntitlementValue",
    "ElectronicAddress",
    "ElectronicAddressParam",
    "Entitlement",
    "EntitlementCheck",
    "EntitlementCheckFeature",
    "EntitlementCheckLimit",
    "EntitlementCheckLimitBehavior",
    "EntitlementCheckLimitBehaviorLiteral",
    "EntitlementCheckPeriod",
    "EntitlementCheckReason",
    "EntitlementCheckReasonLiteral",
    "EntitlementCheckReasonType",
    "EntitlementCheckReasonTypeLiteral",
    "EntitlementCondition",
    "EntitlementContribution",
    "EntitlementEffect",
    "EntitlementEffectLiteral",
    "EntitlementId",
    "EntitlementLevel",
    "EntitlementLevelLiteral",
    "EntitlementLevelState",
    "EntitlementListResponse",
    "EntitlementOverageBehavior",
    "EntitlementOverageBehaviorLiteral",
    "EntitlementProductRef",
    "EntitlementSnapshot",
    "EntitlementSpecRequest",
    "EntitlementSpecRequestParam",
    "EntitlementTier",
    "EntitlementTierLiteral",
    "EntitlementValue",
    "EntitlementValueParam",
    "ErrorCode",
    "ErrorCodeLiteral",
    "Event",
    "EventParam",
    "EventChangeResponse",
    "EventId",
    "EventType",
    "EventTypeLiteral",
    "ExistingPriceRef",
    "ExistingPriceRefParam",
    "ExistingProductRef",
    "ExistingProductRefParam",
    "ExternalPaymentMethodConfig",
    "ExternalPaymentMethodConfigParam",
    "ExtraComponent",
    "ExtraComponentParam",
    "ExtraRecurringBillingTypeEnum",
    "ExtraRecurringBillingTypeEnumLiteral",
    "ExtraRecurringFeeStructure",
    "ExtraRecurringFeeStructureParam",
    "ExtraRecurringPlanFee",
    "ExtraRecurringPlanFeeParam",
    "ExtraRecurringPricing",
    "ExtraRecurringPricingParam",
    "Feature",
    "FeatureId",
    "FeatureKind",
    "FeatureKindLiteral",
    "FeatureLimitSpec",
    "FeatureLimitSpecParam",
    "FeatureListResponse",
    "FeaturePolicy",
    "FeaturePolicyParam",
    "FeatureRef",
    "FeatureScope",
    "FeatureScopeLiteral",
    "FeatureStatus",
    "FeatureStatusLiteral",
    "FeatureType",
    "FeatureTypeParam",
    "FeatureValueSpec",
    "FeatureValueSpecParam",
    "FeatureValueType",
    "FeatureValueTypeLiteral",
    "Fee",
    "FeeParam",
    "FeeCreditUnit",
    "FixedDiscount",
    "FixedDiscountParam",
    "FixedWindowResetPeriod",
    "FixedWindowResetPeriodParam",
    "GetCheckoutSessionResponse",
    "GroupedUsage",
    "IngestEventsRequest",
    "IngestEventsRequestParam",
    "IngestEventsResponse",
    "IngestFailure",
    "IntrospectionRequest",
    "IntrospectionRequestParam",
    "Invoice",
    "InvoiceCustomPropertiesRequest",
    "InvoiceCustomPropertiesRequestParam",
    "InvoiceDocumentsEvent",
    "InvoiceDocumentsEventData",
    "InvoiceEvent",
    "InvoiceEventData",
    "InvoiceId",
    "InvoiceLineCreditUnit",
    "InvoiceLineItem",
    "InvoiceLineUsageBreakdown",
    "InvoiceLineUsageBreakdownItem",
    "InvoiceListResponse",
    "InvoicePaymentStatus",
    "InvoicePaymentStatusLiteral",
    "InvoiceStatus",
    "InvoiceStatusLiteral",
    "InvoiceType",
    "InvoiceTypeLiteral",
    "InvoicingEntityId",
    "IssueLicenseRequest",
    "IssueLicenseRequestParam",
    "IssueLicenseResponse",
    "IssueOfflineLicenseRequest",
    "IssueOfflineLicenseRequestParam",
    "JsonConfigValue",
    "JsonConfigValueParam",
    "LedgerEntry",
    "LedgerEntryId",
    "LedgerEntryType",
    "LedgerEntryTypeLiteral",
    "LedgerListResponse",
    "LevelExplain",
    "License",
    "LicenseActivationCode",
    "LicenseId",
    "LicenseListResponse",
    "LicenseSigningKey",
    "LicenseSigningKeyStatus",
    "LicenseSigningKeyStatusLiteral",
    "LicenseSigningKeysResponse",
    "LicenseStatus",
    "LicenseStatusLiteral",
    "LicensingEndpoints",
    "LimitCountedBy",
    "LimitCountedByLiteral",
    "LinkedSegmentationMatrix",
    "LinkedSegmentationMatrixParam",
    "ListCheckoutSessionsResponse",
    "ListCustomerUsageCostsGranularity",
    "ListCustomerUsageCostsGranularityLiteral",
    "ListSubscriptionUsageCostsGranularity",
    "ListSubscriptionUsageCostsGranularityLiteral",
    "MatrixDimension",
    "MatrixDimensionParam",
    "MatrixPlanPricing",
    "MatrixPlanPricingParam",
    "MatrixPricing",
    "MatrixPricingParam",
    "MatrixRow",
    "MatrixRowParam",
    "MeteredEffectiveEntitlementValue",
    "MeteredEntitlementSpec",
    "MeteredEntitlementUsage",
    "MeteredEntitlementValue",
    "MeteredEntitlementValueParam",
    "MeteredFeatureType",
    "MeteredFeatureTypeParam",
    "MeteredResolvedEntitlementValue",
    "Metric",
    "MetricDimension",
    "MetricDimensionParam",
    "MetricEvent",
    "MetricEventData",
    "MetricFilter",
    "MetricFilterParam",
    "MetricFilterOperator",
    "MetricFilterOperatorLiteral",
    "MetricListResponse",
    "MetricSegmentationMatrix",
    "MetricSummary",
    "MetricUsage",
    "MinimumCommitment",
    "MinimumCommitmentParam",
    "MinimumCommitmentInput",
    "MinimumCommitmentInputParam",
    "MinimumCommitmentInputScope",
    "MinimumCommitmentInputScopeParam",
    "MinimumCommitmentScope",
    "MinimumCommitmentScopeParam",
    "NeverResetPeriod",
    "NeverResetPeriodParam",
    "NewProductRef",
    "NewProductRefParam",
    "NotEntitledEffectiveEntitlementValue",
    "NumberConfigValue",
    "NumberConfigValueParam",
    "OAuthApp",
    "OAuthAppId",
    "OAuthAppWithSecret",
    "OAuthAppsResponse",
    "OAuthErrorCode",
    "OAuthErrorCodeLiteral",
    "OAuthErrorResponse",
    "OfferApplicationSource",
    "OfferApplicationSourceLiteral",
    "OfferAppliedEventData",
    "OfferAppliedWebhookEvent",
    "OfferGrantEndReason",
    "OfferGrantEndReasonLiteral",
    "OfferGrantEndedEventData",
    "OfferGrantEndedWebhookEvent",
    "OfferGrantId",
    "OfferGrantType",
    "OfferGrantTypeLiteral",
    "OfferId",
    "OfflineLicense",
    "OnboardingLinkResponse",
    "OnboardingMode",
    "OnboardingModeLiteral",
    "OneTimeFee",
    "OneTimeFeeStructure",
    "OneTimeFeeStructureParam",
    "OneTimePlanFee",
    "OneTimePlanFeeParam",
    "OneTimePricing",
    "OneTimePricingParam",
    "OnlineMethodConfig",
    "OnlineMethodConfigParam",
    "OnlineMethodsConfig",
    "OnlineMethodsConfigParam",
    "OnlinePaymentMethodConfig",
    "OnlinePaymentMethodConfigParam",
    "OrganizationId",
    "PackagePlanPricing",
    "PackagePlanPricingParam",
    "PackagePricing",
    "PackagePricingParam",
    "PaginationResponse",
    "PatchPlanRequest",
    "PatchPlanRequestParam",
    "PatchWalletRequest",
    "PatchWalletRequestParam",
    "PaymentEvent",
    "PaymentMethodInfo",
    "PaymentMethodTypeEnum",
    "PaymentMethodTypeEnumLiteral",
    "PaymentMethodsConfig",
    "PaymentMethodsConfigParam",
    "PaymentStatusEnum",
    "PaymentStatusEnumLiteral",
    "PaymentTransactionId",
    "PaymentTypeEnum",
    "PaymentTypeEnumLiteral",
    "PendingScheduledEvent",
    "PerUnitPlanPricing",
    "PerUnitPlanPricingParam",
    "PerUnitPricing",
    "PerUnitPricingParam",
    "PercentageDiscount",
    "PercentageDiscountParam",
    "PercentagePricing",
    "PercentagePricingParam",
    "Plan",
    "PlanAddOnInput",
    "PlanAddOnInputParam",
    "PlanEvent",
    "PlanEventData",
    "PlanFeeCreditUnit",
    "PlanFeeCreditUnitParam",
    "PlanId",
    "PlanListResponse",
    "PlanOption",
    "PlanOptionId",
    "PlanStatusEnum",
    "PlanStatusEnumLiteral",
    "PlanTypeEnum",
    "PlanTypeEnumLiteral",
    "PlanUsagePricingModel",
    "PlanUsagePricingModelParam",
    "PlanUsagePricingModelDynamic",
    "PlanUsagePricingModelDynamicParam",
    "PlanVersionId",
    "PlanVersionListResponse",
    "PlanVersionSummary",
    "PolicyAtLimit",
    "PolicyAtLimitLiteral",
    "PolicyPeriod",
    "PolicyPeriodParam",
    "PolicyResets",
    "PolicyResetsLiteral",
    "PriceChangeEventData",
    "PriceChangeLine",
    "PriceChangeWebhookEvent",
    "PriceComponent",
    "PriceComponentId",
    "PriceComponentInput",
    "PriceComponentInputParam",
    "PriceEntry",
    "PriceEntryParam",
    "PriceId",
    "PriceInput",
    "PriceInputParam",
    "PriceLineChange",
    "PriceLineChangeLiteral",
    "Pricing",
    "PricingParam",
    "Product",
    "ProductEvent",
    "ProductEventData",
    "ProductFamily",
    "ProductFamilyCreateRequest",
    "ProductFamilyCreateRequestParam",
    "ProductFamilyId",
    "ProductFamilyListResponse",
    "ProductFeeStructure",
    "ProductFeeStructureParam",
    "ProductFeeTypeEnum",
    "ProductFeeTypeEnumLiteral",
    "ProductId",
    "ProductListResponse",
    "ProductRef",
    "ProductRefParam",
    "ProductsScope",
    "ProductsScopeParam",
    "PropertyConfig",
    "PropertyConfigParam",
    "QuoteEvent",
    "QuoteEventData",
    "QuoteId",
    "RateCardPlanPricing",
    "RateCardPlanPricingParam",
    "RateCardPricing",
    "RateCardPricingParam",
    "RateCardUnmatched",
    "RateCardUnmatchedLiteral",
    "RateFee",
    "RateFeeStructure",
    "RateFeeStructureParam",
    "RatePlanFee",
    "RatePlanFeeParam",
    "RatePricing",
    "RatePricingParam",
    "RecordInvoicePaymentRequest",
    "RecordInvoicePaymentRequestParam",
    "RecurringFee",
    "RefundEventData",
    "RefundMode",
    "RefundModeLiteral",
    "RenewalMode",
    "RenewalModeLiteral",
    "RenewalSource",
    "RenewalSourceLiteral",
    "RenewalUpcomingEventData",
    "RenewalUpcomingWebhookEvent",
    "ReplacePlanRequest",
    "ReplacePlanRequestParam",
    "ResetPeriod",
    "ResetPeriodParam",
    "ResolvedEntitlement",
    "ResolvedEntitlementListResponse",
    "ResolvedEntitlementValue",
    "ResourceId",
    "ResourceTypeId",
    "RestErrorResponse",
    "RetentionContactRequestEventData",
    "RetentionContactRequestWebhookEvent",
    "RetentionOfferKind",
    "RetentionOfferKindLiteral",
    "RetentionOutcome",
    "RetentionOutcomeLiteral",
    "RetentionSessionEventData",
    "RetentionSessionId",
    "RetentionSessionWebhookEvent",
    "ReversalKind",
    "ReversalKindLiteral",
    "ReverseInvoicePaymentRequest",
    "ReverseInvoicePaymentRequestParam",
    "RevocationRequest",
    "RevocationRequestParam",
    "RevokeLicenseRequest",
    "RevokeLicenseRequestParam",
    "RolloutId",
    "RotatedSecret",
    "ScheduledEventId",
    "ScheduledEventType",
    "ScheduledEventTypeLiteral",
    "SelectOption",
    "SelectOptionParam",
    "ShippingAddress",
    "ShippingAddressParam",
    "SlidingWindowResetPeriod",
    "SlidingWindowResetPeriodParam",
    "SlotDowngradePolicyEnum",
    "SlotDowngradePolicyEnumLiteral",
    "SlotFee",
    "SlotFeeStructure",
    "SlotFeeStructureParam",
    "SlotPlanFee",
    "SlotPlanFeeParam",
    "SlotPricing",
    "SlotPricingParam",
    "SlotUpgradePolicyEnum",
    "SlotUpgradePolicyEnumLiteral",
    "SnapshotEntitlement",
    "SnapshotLevel",
    "SpendLimitAlertEventData",
    "SpendLimitAlertWebhookEvent",
    "SpendLimitId",
    "SubLineItem",
    "Subscription",
    "SubscriptionActivationConditionEnum",
    "SubscriptionActivationConditionEnumLiteral",
    "SubscriptionAddOn",
    "SubscriptionAddOnCustomization",
    "SubscriptionAddOnCustomizationParam",
    "SubscriptionAddOnId",
    "SubscriptionAddOnParameterization",
    "SubscriptionAddOnParameterizationParam",
    "SubscriptionAddOnPriceOverride",
    "SubscriptionAddOnPriceOverrideParam",
    "SubscriptionComponent",
    "SubscriptionCoupon",
    "SubscriptionCreateRequest",
    "SubscriptionCreateRequestParam",
    "SubscriptionCredit",
    "SubscriptionDetails",
    "SubscriptionEvent",
    "SubscriptionEventData",
    "SubscriptionFee",
    "SubscriptionFeeBillingPeriodEnum",
    "SubscriptionFeeBillingPeriodEnumLiteral",
    "SubscriptionGrant",
    "SubscriptionId",
    "SubscriptionListResponse",
    "SubscriptionOrigin",
    "SubscriptionOriginLiteral",
    "SubscriptionStatusEnum",
    "SubscriptionStatusEnumLiteral",
    "SubscriptionUpdateRequest",
    "SubscriptionUpdateRequestParam",
    "SubscriptionUpdateResponse",
    "SubscriptionUpdateType",
    "SubscriptionUpdateTypeLiteral",
    "TaxBreakdownItem",
    "TaxExemptionType",
    "TaxExemptionTypeLiteral",
    "TenantId",
    "TermRate",
    "TermRateParam",
    "TextConfigValue",
    "TextConfigValueParam",
    "TierRow",
    "TierRowParam",
    "TieredPlanPricing",
    "TieredPlanPricingParam",
    "TieredPricing",
    "TieredPricingParam",
    "TokenIntrospectionResponse",
    "TokenRequest",
    "TokenRequestParam",
    "TokenResponse",
    "TopUpCollection",
    "TopUpCollectionLiteral",
    "TopUpResponse",
    "TopUpStatus",
    "TopUpStatusLiteral",
    "Transaction",
    "TrialConfig",
    "TrialConfigParam",
    "TrialEndOutcome",
    "TrialEndOutcomeLiteral",
    "TrialEndedEventData",
    "TrialEndedWebhookEvent",
    "TrialEndingEventData",
    "TrialEndingWebhookEvent",
    "UnattributedMetricUsage",
    "UnattributedUsageResponse",
    "UnitConversion",
    "UnitConversionParam",
    "UnitConversionRoundingEnum",
    "UnitConversionRoundingEnumLiteral",
    "UpdateAddOnRequest",
    "UpdateAddOnRequestParam",
    "UpdateCouponRequest",
    "UpdateCouponRequestParam",
    "UpdateEntitlementRequest",
    "UpdateEntitlementRequestParam",
    "UpdateFeatureRequest",
    "UpdateFeatureRequestParam",
    "UpdateMetricRequest",
    "UpdateMetricRequestParam",
    "UpdateProductRequest",
    "UpdateProductRequestParam",
    "UpdateWebhookEndpointRequest",
    "UpdateWebhookEndpointRequestParam",
    "UsageAtZero",
    "UsageAtZeroLiteral",
    "UsageCost",
    "UsageCostListResponse",
    "UsageCostRow",
    "UsageCostUnit",
    "UsageCostUnitLiteral",
    "UsageEvent",
    "UsageEventListResponse",
    "UsageFee",
    "UsageFeeStructure",
    "UsageFeeStructureParam",
    "UsageFilter",
    "UsageFilterParam",
    "UsageLimitId",
    "UsageModelEnum",
    "UsageModelEnumLiteral",
    "UsagePlanFee",
    "UsagePlanFeeParam",
    "UsagePricing",
    "UsagePricingParam",
    "UsagePricingModel",
    "UsagePricingModelParam",
    "UsagePricingModelDynamic",
    "UsagePricingModelDynamicParam",
    "UsageResponse",
    "UsageSource",
    "UsageSourceLiteral",
    "VoidEventRequest",
    "VoidEventRequestParam",
    "VolumePlanPricing",
    "VolumePlanPricingParam",
    "VolumePricing",
    "VolumePricingParam",
    "Wallet",
    "WalletBalanceLowEvent",
    "WalletBalanceLowEventData",
    "WalletCheck",
    "WalletCreditRecoveredEvent",
    "WalletCreditRecoveredEventData",
    "WalletCreditUnrecoveredEvent",
    "WalletCreditUnrecoveredEventData",
    "WalletDebitedEvent",
    "WalletDebitedEventData",
    "WalletDepletedEvent",
    "WalletDepletedEventData",
    "WalletFundedEvent",
    "WalletFundedEventData",
    "WalletListResponse",
    "WalletRecoveredEvent",
    "WalletRecoveredEventData",
    "WebhookDelivery",
    "WebhookDeliveryId",
    "WebhookDeliveryListResponse",
    "WebhookDeliveryStatus",
    "WebhookDeliveryStatusLiteral",
    "WebhookEndpoint",
    "WebhookEndpointDisabledReason",
    "WebhookEndpointDisabledReasonLiteral",
    "WebhookEndpointId",
    "WebhookEndpointListResponse",
    "WebhookEndpointSecret",
    "WebhookHeader",
    "WebhookHeaderInput",
    "WebhookHeaderInputParam",
    "WebhookOutSpendLimitAction",
    "WebhookOutSpendLimitActionLiteral",
    "WebhookOutSpendLimitSetBy",
    "WebhookOutSpendLimitSetByLiteral",
]
