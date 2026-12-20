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
    from .accept_feature_request import AcceptFeatureRequest, AcceptFeatureRequestParam
    from .accept_quote import AcceptQuote, AcceptQuoteParam
    from .acquisition import Acquisition, AcquisitionParam
    from .acquisition_motion import AcquisitionMotion, AcquisitionMotionLiteral
    from .activation import Activation, ActivationLiteral
    from .activation_code import ActivationCode
    from .actor_kind import ActorKind, ActorKindLiteral
    from .add_on import AddOn
    from .add_on_changes import AddOnChanges, AddOnChangesParam
    from .add_on_end import AddOnEnd
    from .add_on_end_input import AddOnEndInput, AddOnEndInputParam
    from .add_on_id import AddOnId
    from .add_on_kept import AddOnKept, AddOnKeptParam
    from .add_on_list import AddOnList
    from .add_on_override import AddOnOverride, AddOnOverrideParam
    from .add_on_purchase import AddOnPurchase, AddOnPurchaseParam
    from .add_on_ref import AddOnRef, AddOnRefParam
    from .add_on_removed import AddOnRemoved, AddOnRemovedParam
    from .addon_archived_event import AddonArchivedEvent
    from .addon_created_event import AddonCreatedEvent
    from .addon_updated_event import AddonUpdatedEvent
    from .address import Address, AddressParam
    from .adoption_account import AdoptionAccount
    from .adoption_account_list import AdoptionAccountList
    from .adoption_milestone import AdoptionMilestone
    from .after_trial import AfterTrial
    from .aggregation import Aggregation, AggregationLiteral
    from .alert_id import AlertId
    from .alert_period import AlertPeriod
    from .alert_triggered_event import AlertTriggeredEvent
    from .alert_triggered_event_data import AlertTriggeredEventData
    from .amend_event import AmendEvent, AmendEventParam
    from .amend_subscription import AmendSubscription, AmendSubscriptionParam
    from .amendment_summary import AmendmentSummary
    from .amounts_in import AmountsIn, AmountsInLiteral
    from .api_token_id import ApiTokenId
    from .app_count import AppCount
    from .app_count_explain import AppCountExplain
    from .applied_coupon import AppliedCoupon
    from .applied_coupon_id import AppliedCouponId
    from .applied_coupon_status import AppliedCouponStatus, AppliedCouponStatusLiteral
    from .applies_to import AppliesTo, AppliesToLiteral
    from .apply_offer import ApplyOffer, ApplyOfferParam
    from .at_limit import AtLimit, AtLimitLiteral
    from .at_zero import AtZero, AtZeroLiteral
    from .attributed_to import AttributedTo, AttributedToParam
    from .attribution_preview import AttributionPreview
    from .auto_top_up import AutoTopUp
    from .auto_top_up_cap_reached_event_data import AutoTopUpCapReachedEventData
    from .auto_top_up_consent_changed_event_data import AutoTopUpConsentChangedEventData
    from .auto_top_up_failed_event_data import AutoTopUpFailedEventData
    from .auto_top_up_input import AutoTopUpInput, AutoTopUpInputParam
    from .auto_top_up_method import AutoTopUpMethod, AutoTopUpMethodLiteral
    from .auto_top_up_status import AutoTopUpStatus, AutoTopUpStatusLiteral
    from .await_payment import AwaitPayment, AwaitPaymentParam
    from .bank_transfer_payment import BankTransferPayment, BankTransferPaymentParam
    from .billable_metric_id import BillableMetricId
    from .billed_first import BilledFirst
    from .billing import Billing, BillingLiteral
    from .billing_cycle_reset import BillingCycleReset, BillingCycleResetParam
    from .boolean_feature import BooleanFeature, BooleanFeatureParam
    from .cadence import Cadence, CadenceLiteral
    from .calendar_reset import CalendarReset, CalendarResetParam
    from .caller import Caller
    from .cancel_quote import CancelQuote, CancelQuoteParam
    from .cancel_rollout import CancelRollout, CancelRolloutParam
    from .cancel_subscription import CancelSubscription, CancelSubscriptionParam
    from .cancel_without_payment_method import (
        CancelWithoutPaymentMethod,
        CancelWithoutPaymentMethodParam,
    )
    from .cancellable_anytime import CancellableAnytime, CancellableAnytimeParam
    from .cancellable_at_term_end import CancellableAtTermEnd, CancellableAtTermEndParam
    from .cancellable_with_fee import CancellableWithFee, CancellableWithFeeParam
    from .cancellation import Cancellation
    from .cancellation_confirmed import CancellationConfirmed
    from .cancellation_reason import CancellationReason
    from .cancellation_reason_input import (
        CancellationReasonInput,
        CancellationReasonInputParam,
    )
    from .cancellation_reason_recorded import CancellationReasonRecorded
    from .cancellation_session import CancellationSession
    from .card_extra import CardExtra
    from .card_level import CardLevel
    from .card_levels import CardLevels
    from .card_price import CardPrice
    from .catalog_key import CatalogKey
    from .catalog_ref_input import CatalogRefInput, CatalogRefInputParam
    from .change_actor import ChangeActor, ChangeActorParam
    from .change_checkout import ChangeCheckout
    from .change_checkout_input import ChangeCheckoutInput, ChangeCheckoutInputParam
    from .change_level import ChangeLevel, ChangeLevelParam
    from .change_plan import ChangePlan, ChangePlanParam
    from .change_preview import ChangePreview
    from .change_quantity import ChangeQuantity, ChangeQuantityParam
    from .change_result import ChangeResult
    from .change_status import ChangeStatus, ChangeStatusLiteral
    from .charge import Charge, ChargeParam
    from .charge_changes import ChargeChanges, ChargeChangesParam
    from .charge_origin import ChargeOrigin, ChargeOriginLiteral
    from .charge_override import ChargeOverride, ChargeOverrideParam
    from .charge_price import ChargePrice, ChargePriceParam
    from .check_coupon import CheckCoupon, CheckCouponParam
    from .check_entitlement import CheckEntitlement, CheckEntitlementParam
    from .check_hint import CheckHint, CheckHintLiteral
    from .check_level import CheckLevel
    from .check_reason import CheckReason, CheckReasonLiteral
    from .check_reason_type import CheckReasonType, CheckReasonTypeLiteral
    from .checkout_add_on import CheckoutAddOn
    from .checkout_invoicing import CheckoutInvoicing
    from .checkout_kind import CheckoutKind, CheckoutKindLiteral
    from .checkout_payment_kept_as_credit_event_data import (
        CheckoutPaymentKeptAsCreditEventData,
    )
    from .checkout_session import CheckoutSession
    from .checkout_session_id import CheckoutSessionId
    from .checkout_session_list import CheckoutSessionList
    from .checkout_session_payment_kept_as_credit_event import (
        CheckoutSessionPaymentKeptAsCreditEvent,
    )
    from .checkout_status import CheckoutStatus, CheckoutStatusLiteral
    from .connected_account import ConnectedAccount
    from .connected_account_id import ConnectedAccountId
    from .connected_account_list import ConnectedAccountList
    from .connection_status import ConnectionStatus, ConnectionStatusLiteral
    from .connection_type import ConnectionType, ConnectionTypeLiteral
    from .contract_charge import ContractCharge
    from .contract_charge_type import ContractChargeType, ContractChargeTypeLiteral
    from .contract_value import ContractValue
    from .contribution import Contribution
    from .conversion_error import ConversionError
    from .convert_without_payment_method import (
        ConvertWithoutPaymentMethod,
        ConvertWithoutPaymentMethodParam,
    )
    from .cost_bucket import CostBucket
    from .cost_input import CostInput, CostInputParam
    from .country_code import CountryCode
    from .coupon import Coupon
    from .coupon_applies_to import CouponAppliesTo, CouponAppliesToParam
    from .coupon_applies_to_patch import CouponAppliesToPatch, CouponAppliesToPatchParam
    from .coupon_archived_event import CouponArchivedEvent
    from .coupon_charge_kind import CouponChargeKind, CouponChargeKindLiteral
    from .coupon_check import CouponCheck
    from .coupon_created_event import CouponCreatedEvent
    from .coupon_discount import CouponDiscount, CouponDiscountParam
    from .coupon_eligibility import CouponEligibility, CouponEligibilityParam
    from .coupon_id import CouponId
    from .coupon_list import CouponList
    from .coupon_property_match import CouponPropertyMatch, CouponPropertyMatchParam
    from .coupon_ref import CouponRef
    from .coupon_refusal import CouponRefusal
    from .coupon_refusal_code import CouponRefusalCode, CouponRefusalCodeLiteral
    from .coupon_refusal_reason import CouponRefusalReason, CouponRefusalReasonLiteral
    from .coupon_status import CouponStatus, CouponStatusLiteral
    from .coupon_updated_event import CouponUpdatedEvent
    from .create_add_on import CreateAddOn, CreateAddOnParam
    from .create_charges import CreateCharges, CreateChargesParam
    from .create_checkout_session import (
        CreateCheckoutSession,
        CreateCheckoutSessionParam,
    )
    from .create_connected_account import (
        CreateConnectedAccount,
        CreateConnectedAccountParam,
    )
    from .create_coupon import CreateCoupon, CreateCouponParam
    from .create_credit_grant import CreateCreditGrant, CreateCreditGrantParam
    from .create_credit_unit import CreateCreditUnit, CreateCreditUnitParam
    from .create_custom_property_definition import (
        CreateCustomPropertyDefinition,
        CreateCustomPropertyDefinitionParam,
    )
    from .create_customer import CreateCustomer, CreateCustomerParam
    from .create_entitlement_override import (
        CreateEntitlementOverride,
        CreateEntitlementOverrideParam,
    )
    from .create_feature import CreateFeature, CreateFeatureParam
    from .create_feature_request import CreateFeatureRequest, CreateFeatureRequestParam
    from .create_feature_request_item import (
        CreateFeatureRequestItem,
        CreateFeatureRequestItemParam,
    )
    from .create_invoice import CreateInvoice, CreateInvoiceParam
    from .create_license import CreateLicense, CreateLicenseParam
    from .create_managed_quantity import (
        CreateManagedQuantity,
        CreateManagedQuantityParam,
    )
    from .create_metric import CreateMetric, CreateMetricParam
    from .create_o_auth_app import CreateOAuthApp, CreateOAuthAppParam
    from .create_offer import CreateOffer, CreateOfferParam
    from .create_onboarding_link import CreateOnboardingLink, CreateOnboardingLinkParam
    from .create_phase import CreatePhase, CreatePhaseParam
    from .create_plan import CreatePlan, CreatePlanParam
    from .create_plan_entitlement import (
        CreatePlanEntitlement,
        CreatePlanEntitlementParam,
    )
    from .create_portal_token import CreatePortalToken, CreatePortalTokenParam
    from .create_product import CreateProduct, CreateProductParam
    from .create_product_family import CreateProductFamily, CreateProductFamilyParam
    from .create_quote import CreateQuote, CreateQuoteParam
    from .create_rate_card import CreateRateCard, CreateRateCardParam
    from .create_resource_type import CreateResourceType, CreateResourceTypeParam
    from .create_retention_offer import CreateRetentionOffer, CreateRetentionOfferParam
    from .create_retention_reason import (
        CreateRetentionReason,
        CreateRetentionReasonParam,
    )
    from .create_rollout import CreateRollout, CreateRolloutParam
    from .create_spend_limit import CreateSpendLimit, CreateSpendLimitParam
    from .create_subscription import CreateSubscription, CreateSubscriptionParam
    from .create_subscription_add_on import (
        CreateSubscriptionAddOn,
        CreateSubscriptionAddOnParam,
    )
    from .create_top_up import CreateTopUp, CreateTopUpParam
    from .create_webhook_endpoint import (
        CreateWebhookEndpoint,
        CreateWebhookEndpointParam,
    )
    from .created_connected_account import CreatedConnectedAccount
    from .created_o_auth_app import CreatedOAuthApp
    from .created_webhook_endpoint import CreatedWebhookEndpoint
    from .credit_balance_explain import CreditBalanceExplain
    from .credit_discount import CreditDiscount, CreditDiscountParam
    from .credit_grant import CreditGrant, CreditGrantParam
    from .credit_grant_expired_event import CreditGrantExpiredEvent
    from .credit_grant_expired_event_data import CreditGrantExpiredEventData
    from .credit_grant_id import CreditGrantId
    from .credit_grant_updated_event import CreditGrantUpdatedEvent
    from .credit_grant_updated_event_data import CreditGrantUpdatedEventData
    from .credit_note import CreditNote
    from .credit_note_created_event import CreditNoteCreatedEvent
    from .credit_note_finalized_event import CreditNoteFinalizedEvent
    from .credit_note_id import CreditNoteId
    from .credit_note_list import CreditNoteList
    from .credit_note_origin import CreditNoteOrigin, CreditNoteOriginLiteral
    from .credit_note_ref import CreditNoteRef
    from .credit_note_status import CreditNoteStatus, CreditNoteStatusLiteral
    from .credit_note_type import CreditNoteType, CreditNoteTypeLiteral
    from .credit_note_voided_event import CreditNoteVoidedEvent
    from .credit_overage_price import CreditOveragePrice, CreditOveragePriceParam
    from .credit_rule import CreditRule, CreditRuleParam
    from .credit_scope import CreditScope, CreditScopeLiteral
    from .credit_unit import CreditUnit
    from .credit_unit_id import CreditUnitId
    from .credit_unit_list import CreditUnitList
    from .credit_unit_ref import CreditUnitRef
    from .credited_line import CreditedLine, CreditedLineParam
    from .credited_sub_line import CreditedSubLine, CreditedSubLineParam
    from .credits_locked import CreditsLocked, CreditsLockedLiteral
    from .current_period import CurrentPeriod
    from .custom_card_price import CustomCardPrice
    from .custom_minimum import CustomMinimum, CustomMinimumParam
    from .custom_property_config import CustomPropertyConfig, CustomPropertyConfigParam
    from .custom_property_definition import CustomPropertyDefinition
    from .custom_property_definition_id import CustomPropertyDefinitionId
    from .custom_property_definition_list import CustomPropertyDefinitionList
    from .custom_property_entity import (
        CustomPropertyEntity,
        CustomPropertyEntityLiteral,
    )
    from .custom_property_option import CustomPropertyOption, CustomPropertyOptionParam
    from .custom_property_type import CustomPropertyType, CustomPropertyTypeLiteral
    from .custom_tax_rate import CustomTaxRate, CustomTaxRateParam
    from .custom_trial import CustomTrial, CustomTrialParam
    from .customer import Customer
    from .customer_actions import CustomerActions, CustomerActionsParam
    from .customer_adoption import CustomerAdoption
    from .customer_attribution import CustomerAttribution, CustomerAttributionParam
    from .customer_created_event import CustomerCreatedEvent
    from .customer_credit_grant import CustomerCreditGrant
    from .customer_credit_grant_list import CustomerCreditGrantList
    from .customer_entitlement import CustomerEntitlement
    from .customer_entitlement_read import CustomerEntitlementRead
    from .customer_id import CustomerId
    from .customer_invoicing import CustomerInvoicing
    from .customer_invoicing_input import (
        CustomerInvoicingInput,
        CustomerInvoicingInputParam,
    )
    from .customer_kind import CustomerKind, CustomerKindLiteral
    from .customer_list import CustomerList
    from .customer_payment_method_id import CustomerPaymentMethodId
    from .customer_ref import CustomerRef
    from .customer_signal_escalated_event import CustomerSignalEscalatedEvent
    from .customer_signal_event_data import CustomerSignalEventData
    from .customer_signal_raised_event import CustomerSignalRaisedEvent
    from .customer_signal_resolved_event import CustomerSignalResolvedEvent
    from .customer_signal_summary import CustomerSignalSummary
    from .customer_tax import CustomerTax
    from .customer_tax_input import CustomerTaxInput, CustomerTaxInputParam
    from .customer_updated_event import CustomerUpdatedEvent
    from .dated_add_on import DatedAddOn
    from .dated_discount import DatedDiscount
    from .dates import Dates
    from .days_duration import DaysDuration, DaysDurationParam
    from .deciding_candidate import DecidingCandidate
    from .decline_feature_request import (
        DeclineFeatureRequest,
        DeclineFeatureRequestParam,
    )
    from .default_reach import DefaultReach, DefaultReachLiteral
    from .deleted_invoice import DeletedInvoice
    from .delivery_status import DeliveryStatus, DeliveryStatusLiteral
    from .denomination import Denomination, DenominationLiteral
    from .denomination_input import DenominationInput, DenominationInputLiteral
    from .dimension_rate import DimensionRate, DimensionRateParam
    from .dimension_rates_model import DimensionRatesModel, DimensionRatesModelParam
    from .direction import Direction, DirectionLiteral
    from .disabled_reason import DisabledReason, DisabledReasonLiteral
    from .discard_reason import DiscardReason, DiscardReasonLiteral
    from .discount_value import DiscountValue, DiscountValueParam
    from .document import Document
    from .document_coupon import DocumentCoupon
    from .document_customer import DocumentCustomer
    from .document_files import DocumentFiles
    from .document_line import DocumentLine
    from .document_tax import DocumentTax
    from .document_type import DocumentType, DocumentTypeLiteral
    from .dunning_status import DunningStatus, DunningStatusLiteral
    from .duplicate_quote import DuplicateQuote, DuplicateQuoteParam
    from .duration import Duration
    from .duration_input import DurationInput, DurationInputParam
    from .dynamic_model import DynamicModel, DynamicModelParam
    from .e_invoicing_status import EInvoicingStatus, EInvoicingStatusLiteral
    from .early_termination import EarlyTermination
    from .edition import Edition, EditionLiteral
    from .electronic_address import ElectronicAddress, ElectronicAddressParam
    from .end_term_early_input import EndTermEarlyInput, EndTermEarlyInputParam
    from .entitlement import Entitlement
    from .entitlement_alert_event_data import EntitlementAlertEventData
    from .entitlement_check import EntitlementCheck
    from .entitlement_effect import EntitlementEffect, EntitlementEffectLiteral
    from .entitlement_history import EntitlementHistory
    from .entitlement_id import EntitlementId
    from .entitlement_input import EntitlementInput, EntitlementInputParam
    from .entitlement_level import EntitlementLevel
    from .entitlement_limit_reached_event import EntitlementLimitReachedEvent
    from .entitlement_override_ended_event import EntitlementOverrideEndedEvent
    from .entitlement_override_ending_soon_event import (
        EntitlementOverrideEndingSoonEvent,
    )
    from .entitlement_override_list import EntitlementOverrideList
    from .entitlement_owner import EntitlementOwner, EntitlementOwnerParam
    from .entitlement_snapshot import EntitlementSnapshot
    from .entitlement_tier import EntitlementTier, EntitlementTierLiteral
    from .entitlement_usage_threshold_reached_event import (
        EntitlementUsageThresholdReachedEvent,
    )
    from .entitlement_value import EntitlementValue, EntitlementValueParam
    from .entity_activity_id import EntityActivityId
    from .estimate_usage import EstimateUsage, EstimateUsageParam
    from .event_actor import EventActor
    from .event_actor_type import EventActorType, EventActorTypeLiteral
    from .event_change import EventChange
    from .event_cost import EventCost
    from .event_id import EventId
    from .event_property_value import EventPropertyValue
    from .event_type import EventType, EventTypeLiteral
    from .expiry import Expiry, ExpiryParam
    from .expiry_unit import ExpiryUnit, ExpiryUnitLiteral
    from .extend_trial import ExtendTrial, ExtendTrialParam
    from .external_payment import ExternalPayment, ExternalPaymentParam
    from .extra_kind import ExtraKind, ExtraKindLiteral
    from .feature import Feature
    from .feature_id import FeatureId
    from .feature_kind import FeatureKind, FeatureKindLiteral
    from .feature_list import FeatureList
    from .feature_ref import FeatureRef, FeatureRefParam
    from .feature_request import FeatureRequest
    from .feature_request_created_event import FeatureRequestCreatedEvent
    from .feature_request_grant_input import (
        FeatureRequestGrantInput,
        FeatureRequestGrantInputParam,
    )
    from .feature_request_item import FeatureRequestItem
    from .feature_request_list import FeatureRequestList
    from .feature_request_resolved_event import FeatureRequestResolvedEvent
    from .feature_request_source import (
        FeatureRequestSource,
        FeatureRequestSourceLiteral,
    )
    from .feature_request_status import (
        FeatureRequestStatus,
        FeatureRequestStatusLiteral,
    )
    from .feature_status import FeatureStatus, FeatureStatusLiteral
    from .feature_type import FeatureType, FeatureTypeParam
    from .feature_value_type import FeatureValueType, FeatureValueTypeLiteral
    from .field_error import FieldError
    from .field_error_code import FieldErrorCode, FieldErrorCodeLiteral
    from .filter import Filter, FilterParam
    from .filter_op import FilterOp, FilterOpLiteral
    from .first_charge_estimate import FirstChargeEstimate
    from .fixed_discount import FixedDiscount, FixedDiscountParam
    from .fixed_quantity import FixedQuantity, FixedQuantityParam
    from .fixed_termination_fee import FixedTerminationFee, FixedTerminationFeeParam
    from .fixed_window_reset import FixedWindowReset, FixedWindowResetParam
    from .flat_model import FlatModel, FlatModelParam
    from .forever_duration import ForeverDuration, ForeverDurationParam
    from .get_plan_version import GetPlanVersion, GetPlanVersionLiteral
    from .graduated_model import GraduatedModel, GraduatedModelParam
    from .grant_dates import GrantDates
    from .grant_kind import GrantKind, GrantKindLiteral
    from .grant_lapse_reason import GrantLapseReason, GrantLapseReasonLiteral
    from .grant_source import GrantSource, GrantSourceLiteral
    from .grant_status import GrantStatus, GrantStatusLiteral
    from .grant_type import GrantType, GrantTypeLiteral
    from .granted_credit_amount import GrantedCreditAmount, GrantedCreditAmountParam
    from .granted_credits import GrantedCredits, GrantedCreditsParam
    from .granularity import Granularity, GranularityLiteral
    from .included_by import IncludedBy, IncludedByLiteral
    from .ingest_event import IngestEvent, IngestEventParam
    from .ingest_events import IngestEvents, IngestEventsParam
    from .ingest_events_result import IngestEventsResult
    from .ingest_rejection import IngestRejection
    from .ingest_segment_events_customer import (
        IngestSegmentEventsCustomer,
        IngestSegmentEventsCustomerLiteral,
    )
    from .invitation import Invitation
    from .invoice import Invoice
    from .invoice_accounting_pdf_generated_event import (
        InvoiceAccountingPdfGeneratedEvent,
    )
    from .invoice_closed_event import InvoiceClosedEvent
    from .invoice_consolidated_event import InvoiceConsolidatedEvent
    from .invoice_created_event import InvoiceCreatedEvent
    from .invoice_deleted_event import InvoiceDeletedEvent
    from .invoice_finalize_failed_event import InvoiceFinalizeFailedEvent
    from .invoice_finalize_failed_event_data import InvoiceFinalizeFailedEventData
    from .invoice_finalize_failure_reason import (
        InvoiceFinalizeFailureReason,
        InvoiceFinalizeFailureReasonLiteral,
    )
    from .invoice_finalized_event import InvoiceFinalizedEvent
    from .invoice_id import InvoiceId
    from .invoice_line_input import InvoiceLineInput, InvoiceLineInputParam
    from .invoice_list import InvoiceList
    from .invoice_marked_uncollectible_event import InvoiceMarkedUncollectibleEvent
    from .invoice_paid_event import InvoicePaidEvent
    from .invoice_payment import InvoicePayment
    from .invoice_payment_link import InvoicePaymentLink
    from .invoice_ref import InvoiceRef
    from .invoice_status import InvoiceStatus, InvoiceStatusLiteral
    from .invoice_type import InvoiceType, InvoiceTypeLiteral
    from .invoice_voided_event import InvoiceVoidedEvent
    from .invoices_duration import InvoicesDuration
    from .invoicing import Invoicing
    from .invoicing_entity import InvoicingEntity
    from .invoicing_entity_id import InvoicingEntityId
    from .invoicing_entity_list import InvoicingEntityList
    from .invoicing_input import InvoicingInput, InvoicingInputParam
    from .invoicing_patch import InvoicingPatch, InvoicingPatchParam
    from .issue_credit_note import IssueCreditNote, IssueCreditNoteParam
    from .issued_license_response import IssuedLicenseResponse
    from .issued_status import IssuedStatus, IssuedStatusLiteral
    from .json_value import JsonValue, JsonValueParam
    from .last_set import LastSet
    from .ledger_entry import LedgerEntry
    from .ledger_entry_id import LedgerEntryId
    from .ledger_entry_list import LedgerEntryList
    from .ledger_entry_type import LedgerEntryType, LedgerEntryTypeLiteral
    from .legacy_model import LegacyModel, LegacyModelParam
    from .level import Level, LevelParam
    from .level_explain import LevelExplain
    from .level_kind import LevelKind, LevelKindLiteral
    from .level_resource import LevelResource
    from .levels_model import LevelsModel, LevelsModelParam
    from .levels_more import LevelsMore
    from .license import License
    from .license_condition import LicenseCondition, LicenseConditionLiteral
    from .license_delivery import LicenseDelivery, LicenseDeliveryLiteral
    from .license_id import LicenseId
    from .license_list import LicenseList
    from .license_status import LicenseStatus, LicenseStatusLiteral
    from .licensing_endpoints import LicensingEndpoints
    from .limit_counted_by import LimitCountedBy, LimitCountedByLiteral
    from .limit_feature import LimitFeature, LimitFeatureParam
    from .limit_value import LimitValue, LimitValueParam
    from .line_billing import LineBilling, LineBillingLiteral
    from .line_credits import LineCredits
    from .line_kind import LineKind, LineKindLiteral
    from .listing import Listing
    from .listing_patch import ListingPatch, ListingPatchParam
    from .litellm_ingest_result import LitellmIngestResult
    from .litellm_rejection import LitellmRejection
    from .managed_quantity import ManagedQuantity
    from .managed_quantity_id import ManagedQuantityId
    from .managed_quantity_list import ManagedQuantityList
    from .managed_quantity_ref import ManagedQuantityRef, ManagedQuantityRefParam
    from .mark_paid import MarkPaid, MarkPaidParam
    from .me_instance import MeInstance
    from .me_key import MeKey
    from .me_key_kind import MeKeyKind, MeKeyKindLiteral
    from .me_license import MeLicense
    from .me_organization import MeOrganization
    from .me_tenant import MeTenant
    from .metered_quantity import MeteredQuantity, MeteredQuantityParam
    from .metric import Metric
    from .metric_archived_event import MetricArchivedEvent
    from .metric_created_event import MetricCreatedEvent
    from .metric_fee_estimate import MetricFeeEstimate
    from .metric_list import MetricList
    from .metric_measure import MetricMeasure, MetricMeasureLiteral
    from .metric_ref import MetricRef
    from .metric_updated_event import MetricUpdatedEvent
    from .metric_usage import MetricUsage
    from .minimum import Minimum, MinimumParam
    from .minimum_of_the_plan import MinimumOfThePlan, MinimumOfThePlanParam
    from .money import Money
    from .months_duration import MonthsDuration, MonthsDurationParam
    from .named_offer import NamedOffer, NamedOfferParam
    from .named_ref import NamedRef
    from .never_reset import NeverReset, NeverResetParam
    from .new_invoice_status import NewInvoiceStatus, NewInvoiceStatusLiteral
    from .next_invoice_change import NextInvoiceChange
    from .no_minimum import NoMinimum, NoMinimumParam
    from .no_offer import NoOffer, NoOfferParam
    from .no_trial import NoTrial, NoTrialParam
    from .notice_waiver_input import NoticeWaiverInput, NoticeWaiverInputParam
    from .notify_customer import NotifyCustomer, NotifyCustomerParam
    from .number_value import NumberValue, NumberValueParam
    from .o_auth_app import OAuthApp
    from .o_auth_app_id import OAuthAppId
    from .o_auth_app_list import OAuthAppList
    from .o_auth_app_secret import OAuthAppSecret
    from .off_value import OffValue, OffValueParam
    from .offer import Offer
    from .offer_add_on_grant import OfferAddOnGrant
    from .offer_add_on_grant_input import (
        OfferAddOnGrantInput,
        OfferAddOnGrantInputParam,
    )
    from .offer_applied_event import OfferAppliedEvent
    from .offer_applied_event_data import OfferAppliedEventData
    from .offer_credit_grant import OfferCreditGrant
    from .offer_credit_grant_input import (
        OfferCreditGrantInput,
        OfferCreditGrantInputParam,
    )
    from .offer_discount_grant import OfferDiscountGrant
    from .offer_discount_grant_input import (
        OfferDiscountGrantInput,
        OfferDiscountGrantInputParam,
    )
    from .offer_eligibility import OfferEligibility, OfferEligibilityParam
    from .offer_entitlement_grant import OfferEntitlementGrant
    from .offer_entitlement_grant_input import (
        OfferEntitlementGrantInput,
        OfferEntitlementGrantInputParam,
    )
    from .offer_grant import OfferGrant
    from .offer_grant_end_reason import OfferGrantEndReason, OfferGrantEndReasonLiteral
    from .offer_grant_ended_event import OfferGrantEndedEvent
    from .offer_grant_ended_event_data import OfferGrantEndedEventData
    from .offer_grant_from import OfferGrantFrom, OfferGrantFromLiteral
    from .offer_grant_id import OfferGrantId
    from .offer_grant_input import OfferGrantInput, OfferGrantInputParam
    from .offer_grant_source import OfferGrantSource
    from .offer_grant_source_type import (
        OfferGrantSourceType,
        OfferGrantSourceTypeLiteral,
    )
    from .offer_grant_window import OfferGrantWindow
    from .offer_grant_window_input import (
        OfferGrantWindowInput,
        OfferGrantWindowInputParam,
    )
    from .offer_id import OfferId
    from .offer_list import OfferList
    from .offer_of_the_plan import OfferOfThePlan, OfferOfThePlanParam
    from .offer_once_per import OfferOncePer, OfferOncePerLiteral
    from .offer_ref import OfferRef
    from .offer_trial import OfferTrial
    from .offer_trial_input import OfferTrialInput, OfferTrialInputParam
    from .offer_trial_patch import OfferTrialPatch, OfferTrialPatchParam
    from .offer_used_by import OfferUsedBy
    from .offline_license import OfflineLicense
    from .on_decrease import OnDecrease, OnDecreaseLiteral
    from .on_increase import OnIncrease, OnIncreaseLiteral
    from .on_value import OnValue, OnValueParam
    from .onboarding_link import OnboardingLink
    from .onboarding_mode import OnboardingMode, OnboardingModeLiteral
    from .online_payment_methods import OnlinePaymentMethods, OnlinePaymentMethodsParam
    from .option_input import OptionInput, OptionInputParam
    from .order import Order, OrderLiteral
    from .organization_id import OrganizationId
    from .origin import Origin
    from .otlp_traces import OtlpTraces
    from .otlp_traces_response import OtlpTracesResponse
    from .override_ending_event_data import OverrideEndingEventData
    from .own_grant import OwnGrant
    from .owner_type import OwnerType, OwnerTypeLiteral
    from .package_model import PackageModel, PackageModelParam
    from .page_option import PageOption
    from .payment_card import PaymentCard
    from .payment_event_data import PaymentEventData
    from .payment_failed_event import PaymentFailedEvent
    from .payment_method import PaymentMethod
    from .payment_method_list import PaymentMethodList
    from .payment_method_option import PaymentMethodOption
    from .payment_method_option_list import PaymentMethodOptionList
    from .payment_method_setup import PaymentMethodSetup
    from .payment_method_setup_input import (
        PaymentMethodSetupInput,
        PaymentMethodSetupInputParam,
    )
    from .payment_method_setup_type import (
        PaymentMethodSetupType,
        PaymentMethodSetupTypeLiteral,
    )
    from .payment_method_type import PaymentMethodType, PaymentMethodTypeLiteral
    from .payment_methods import PaymentMethods, PaymentMethodsParam
    from .payment_reinstated_event import PaymentReinstatedEvent
    from .payment_reversed_event import PaymentReversedEvent
    from .payment_state import PaymentState, PaymentStateLiteral
    from .payment_status import PaymentStatus, PaymentStatusLiteral
    from .payment_succeeded_event import PaymentSucceededEvent
    from .payment_transaction_id import PaymentTransactionId
    from .payment_type import PaymentType, PaymentTypeLiteral
    from .pending_quantity import PendingQuantity
    from .per_unit_model import PerUnitModel, PerUnitModelParam
    from .percentage_discount import PercentageDiscount, PercentageDiscountParam
    from .percentage_model import PercentageModel, PercentageModelParam
    from .phase import Phase
    from .phase_add_on import PhaseAddOn, PhaseAddOnParam
    from .phase_charge import PhaseCharge, PhaseChargeParam
    from .phase_credit import PhaseCredit, PhaseCreditParam
    from .phase_credit_input import PhaseCreditInput, PhaseCreditInputParam
    from .phase_discount import PhaseDiscount, PhaseDiscountParam
    from .phase_discount_input import PhaseDiscountInput, PhaseDiscountInputParam
    from .phase_entitlement import PhaseEntitlement, PhaseEntitlementParam
    from .phase_entitlement_input import (
        PhaseEntitlementInput,
        PhaseEntitlementInputParam,
    )
    from .phase_input import PhaseInput, PhaseInputParam
    from .phase_minimum import PhaseMinimum, PhaseMinimumParam
    from .phase_minimum_amount_variant import (
        PhaseMinimumAmountVariant,
        PhaseMinimumAmountVariantParam,
    )
    from .phase_minimum_ended_variant import (
        PhaseMinimumEndedVariant,
        PhaseMinimumEndedVariantParam,
    )
    from .phase_minimum_kept_variant import (
        PhaseMinimumKeptVariant,
        PhaseMinimumKeptVariantParam,
    )
    from .phase_new_product import PhaseNewProduct, PhaseNewProductParam
    from .phase_plan import PhasePlan, PhasePlanParam
    from .phase_promotion import PhasePromotion, PhasePromotionParam
    from .phase_promotion_input import PhasePromotionInput, PhasePromotionInputParam
    from .phase_seat_floor import PhaseSeatFloor, PhaseSeatFloorParam
    from .plan import Plan
    from .plan_archived_event import PlanArchivedEvent
    from .plan_catalog_offer import PlanCatalogOffer, PlanCatalogOfferParam
    from .plan_created_event import PlanCreatedEvent
    from .plan_draft import PlanDraft, PlanDraftParam
    from .plan_entitlement_list import PlanEntitlementList
    from .plan_id import PlanId
    from .plan_list import PlanList
    from .plan_offer import PlanOffer
    from .plan_offer_input import PlanOfferInput, PlanOfferInputParam
    from .plan_option import PlanOption
    from .plan_own_offer import PlanOwnOffer, PlanOwnOfferParam
    from .plan_phase import PlanPhase, PlanPhaseParam
    from .plan_phases_input import PlanPhasesInput, PlanPhasesInputParam
    from .plan_published_event import PlanPublishedEvent
    from .plan_ref import PlanRef
    from .plan_status import PlanStatus, PlanStatusLiteral
    from .plan_type import PlanType, PlanTypeLiteral
    from .plan_version import PlanVersion
    from .plan_version_list import PlanVersionList
    from .plan_version_summary import PlanVersionSummary
    from .policy import Policy, PolicyParam
    from .portal_access import PortalAccess, PortalAccessLiteral
    from .portal_actions import PortalActions, PortalActionsParam
    from .portal_policy_id import PortalPolicyId
    from .portal_scope import PortalScope, PortalScopeLiteral
    from .portal_token import PortalToken
    from .presented_retention_offer import PresentedRetentionOffer
    from .preset import Preset, PresetLiteral
    from .preview_attribution import PreviewAttribution, PreviewAttributionParam
    from .preview_part import PreviewPart, PreviewPartLiteral
    from .previous_attributes import PreviousAttributes
    from .price_change import PriceChange
    from .price_change_event_data import PriceChangeEventData
    from .price_change_line import PriceChangeLine
    from .price_change_list import PriceChangeList
    from .price_component_id import PriceComponentId
    from .price_credit_unit import PriceCreditUnit, PriceCreditUnitParam
    from .price_id import PriceId
    from .price_line_change import PriceLineChange, PriceLineChangeLiteral
    from .price_model import PriceModel, PriceModelParam
    from .pricing_card import PricingCard
    from .pricing_page import PricingPage
    from .problem import Problem
    from .problem_code import ProblemCode, ProblemCodeLiteral
    from .product import Product
    from .product_archived_event import ProductArchivedEvent
    from .product_created_event import ProductCreatedEvent
    from .product_family import ProductFamily
    from .product_family_id import ProductFamilyId
    from .product_family_list import ProductFamilyList
    from .product_family_ref import ProductFamilyRef
    from .product_id import ProductId
    from .product_list import ProductList
    from .product_ref import ProductRef
    from .product_updated_event import ProductUpdatedEvent
    from .projected_invoice import ProjectedInvoice
    from .projected_line import ProjectedLine
    from .projection_out import ProjectionOut
    from .put_resource import PutResource, PutResourceParam
    from .quantity import Quantity, QuantityParam
    from .quantity_state import QuantityState
    from .quote import Quote
    from .quote_accepted_event import QuoteAcceptedEvent
    from .quote_approval import QuoteApproval, QuoteApprovalLiteral
    from .quote_cancelled_event import QuoteCancelledEvent
    from .quote_charge import QuoteCharge
    from .quote_charge_origin import QuoteChargeOrigin, QuoteChargeOriginLiteral
    from .quote_conversion_failed_event import QuoteConversionFailedEvent
    from .quote_converted_event import QuoteConvertedEvent
    from .quote_countersigner import QuoteCountersigner, QuoteCountersignerParam
    from .quote_declined_event import QuoteDeclinedEvent
    from .quote_event_data import QuoteEventData
    from .quote_expired_event import QuoteExpiredEvent
    from .quote_id import QuoteId
    from .quote_invoicing import QuoteInvoicing
    from .quote_invoicing_input import QuoteInvoicingInput, QuoteInvoicingInputParam
    from .quote_list import QuoteList
    from .quote_minimum_input import QuoteMinimumInput, QuoteMinimumInputParam
    from .quote_offer_grants import QuoteOfferGrants
    from .quote_phase import QuotePhase
    from .quote_recipient import QuoteRecipient, QuoteRecipientParam
    from .quote_recurring_total import QuoteRecurringTotal
    from .quote_section import QuoteSection, QuoteSectionParam
    from .quote_sent_event import QuoteSentEvent
    from .quote_signature import QuoteSignature
    from .quote_signers import QuoteSigners, QuoteSignersParam
    from .quote_status import QuoteStatus, QuoteStatusLiteral
    from .quote_term import QuoteTerm, QuoteTermParam
    from .quote_totals import QuoteTotals
    from .quote_trial import QuoteTrial, QuoteTrialParam
    from .quote_trial_at_end import QuoteTrialAtEnd, QuoteTrialAtEndParam
    from .quoted_add_on import QuotedAddOn
    from .rate import Rate
    from .rate_card import RateCard
    from .rate_card_change import RateCardChange
    from .rate_card_change_kind import RateCardChangeKind, RateCardChangeKindLiteral
    from .rate_card_change_list import RateCardChangeList
    from .rate_card_id import RateCardId
    from .rate_card_list import RateCardList
    from .rate_card_model import RateCardModel, RateCardModelParam
    from .rate_card_summary import RateCardSummary
    from .rate_change import RateChange
    from .rate_input import RateInput, RateInputParam
    from .rate_removal import RateRemoval, RateRemovalParam
    from .rates_set import RatesSet
    from .record_payment import RecordPayment, RecordPaymentParam
    from .recurrence import Recurrence, RecurrenceLiteral
    from .recurring_amount import RecurringAmount
    from .redeem_coupon import RedeemCoupon, RedeemCouponParam
    from .refund_failed_event import RefundFailedEvent
    from .refund_input import RefundInput, RefundInputParam
    from .refund_issued_event import RefundIssuedEvent
    from .refund_method import RefundMethod, RefundMethodLiteral
    from .refund_settled_event import RefundSettledEvent
    from .refund_status import RefundStatus, RefundStatusLiteral
    from .remaining_term_fee import RemainingTermFee, RemainingTermFeeParam
    from .renewal_mode import RenewalMode, RenewalModeLiteral
    from .renewal_source import RenewalSource, RenewalSourceLiteral
    from .renewal_term import RenewalTerm
    from .renewal_upcoming_event_data import RenewalUpcomingEventData
    from .reorder_retention_reasons import (
        ReorderRetentionReasons,
        ReorderRetentionReasonsParam,
    )
    from .report_milestone import ReportMilestone, ReportMilestoneParam
    from .report_usage import ReportUsage, ReportUsageParam
    from .reported_milestone import ReportedMilestone
    from .request_add_on import RequestAddOn, RequestAddOnParam
    from .request_feature import RequestFeature, RequestFeatureParam
    from .request_plan import RequestPlan, RequestPlanParam
    from .request_product import RequestProduct, RequestProductParam
    from .requested_add_on import RequestedAddOn
    from .requested_feature import RequestedFeature
    from .requested_plan import RequestedPlan
    from .requested_product import RequestedProduct
    from .reset import Reset, ResetParam
    from .resource import Resource
    from .resource_id import ResourceId
    from .resource_list import ResourceList
    from .resource_name import ResourceName, ResourceNameParam
    from .resource_ref import ResourceRef
    from .resource_type import ResourceType
    from .resource_type_attribution import (
        ResourceTypeAttribution,
        ResourceTypeAttributionParam,
    )
    from .resource_type_id import ResourceTypeId
    from .resource_type_list import ResourceTypeList
    from .resource_type_ref import ResourceTypeRef
    from .retention_contact_requested_event import RetentionContactRequestedEvent
    from .retention_contact_requested_event_data import (
        RetentionContactRequestedEventData,
    )
    from .retention_offer import RetentionOffer
    from .retention_offer_accepted import RetentionOfferAccepted
    from .retention_offer_definition import RetentionOfferDefinition
    from .retention_offer_id import RetentionOfferId
    from .retention_offer_kind import RetentionOfferKind, RetentionOfferKindLiteral
    from .retention_offer_kind_input import (
        RetentionOfferKindInput,
        RetentionOfferKindInputLiteral,
    )
    from .retention_offer_list import RetentionOfferList
    from .retention_outcome import RetentionOutcome, RetentionOutcomeLiteral
    from .retention_reason import RetentionReason
    from .retention_reason_id import RetentionReasonId
    from .retention_reason_list import RetentionReasonList
    from .retention_session_completed_event import RetentionSessionCompletedEvent
    from .retention_session_completed_event_data import (
        RetentionSessionCompletedEventData,
    )
    from .retention_session_id import RetentionSessionId
    from .retention_settings import RetentionSettings
    from .reversal_kind import ReversalKind, ReversalKindLiteral
    from .reverse_payment import ReversePayment, ReversePaymentParam
    from .revoke_license import RevokeLicense, RevokeLicenseParam
    from .rollout import Rollout
    from .rollout_contract_cap import RolloutContractCap, RolloutContractCapLiteral
    from .rollout_counts import RolloutCounts
    from .rollout_customers_input import (
        RolloutCustomersInput,
        RolloutCustomersInputParam,
    )
    from .rollout_kind import RolloutKind, RolloutKindLiteral
    from .rollout_list import RolloutList
    from .rollout_negotiated_prices import (
        RolloutNegotiatedPrices,
        RolloutNegotiatedPricesLiteral,
    )
    from .rollout_review import RolloutReview, RolloutReviewLiteral
    from .rollout_review_default import (
        RolloutReviewDefault,
        RolloutReviewDefaultLiteral,
    )
    from .rollout_sales_led import RolloutSalesLed, RolloutSalesLedLiteral
    from .rollout_segment import RolloutSegment, RolloutSegmentLiteral
    from .rollout_segment_reason import (
        RolloutSegmentReason,
        RolloutSegmentReasonLiteral,
    )
    from .rollout_settings import RolloutSettings
    from .rollout_settings_input import RolloutSettingsInput, RolloutSettingsInputParam
    from .rollout_status import RolloutStatus, RolloutStatusLiteral
    from .rollout_subscription import RolloutSubscription
    from .rollout_subscription_list import RolloutSubscriptionList
    from .rollout_subscription_status import (
        RolloutSubscriptionStatus,
        RolloutSubscriptionStatusLiteral,
    )
    from .rollout_total import RolloutTotal
    from .rollout_track import RolloutTrack, RolloutTrackLiteral
    from .rollover import Rollover, RolloverParam
    from .rounding import Rounding, RoundingLiteral
    from .schedule_rollout import ScheduleRollout, ScheduleRolloutParam
    from .scheduled_change import ScheduledChange
    from .scheduled_change_list import ScheduledChangeList
    from .scheduled_change_type import ScheduledChangeType, ScheduledChangeTypeLiteral
    from .scheduled_event_id import ScheduledEventId
    from .seat_activation import SeatActivation, SeatActivationLiteral
    from .section_placement import SectionPlacement, SectionPlacementLiteral
    from .segment_context import SegmentContext, SegmentContextParam
    from .segment_track_event import SegmentTrackEvent, SegmentTrackEventParam
    from .send_quote import SendQuote, SendQuoteParam
    from .sent_quote import SentQuote
    from .set_rates import SetRates, SetRatesParam
    from .shipping_address import ShippingAddress, ShippingAddressParam
    from .sign_offline_license import SignOfflineLicense, SignOfflineLicenseParam
    from .signature_level import SignatureLevel, SignatureLevelLiteral
    from .signer_role import SignerRole, SignerRoleLiteral
    from .signing_key import SigningKey
    from .signing_key_status import SigningKeyStatus, SigningKeyStatusLiteral
    from .signing_keys import SigningKeys
    from .signing_link import SigningLink
    from .signing_role import SigningRole, SigningRoleLiteral
    from .signup_input import SignupInput, SignupInputParam
    from .sliding_window_reset import SlidingWindowReset, SlidingWindowResetParam
    from .snapshot_resource import SnapshotResource
    from .spend_limit import SpendLimit
    from .spend_limit_action import SpendLimitAction, SpendLimitActionLiteral
    from .spend_limit_alert_event_data import SpendLimitAlertEventData
    from .spend_limit_cleared_event import SpendLimitClearedEvent
    from .spend_limit_id import SpendLimitId
    from .spend_limit_list import SpendLimitList
    from .spend_limit_reached import SpendLimitReached
    from .spend_limit_reached_event import SpendLimitReachedEvent
    from .spend_limit_set_by import SpendLimitSetBy, SpendLimitSetByLiteral
    from .spend_limit_status import SpendLimitStatus, SpendLimitStatusLiteral
    from .spend_limit_threshold_reached_event import SpendLimitThresholdReachedEvent
    from .sub_line import SubLine
    from .sub_line_tier import SubLineTier
    from .subscribed_add_on import SubscribedAddOn
    from .subscription import Subscription
    from .subscription_add_on_grant import SubscriptionAddOnGrant
    from .subscription_add_on_id import SubscriptionAddOnId
    from .subscription_cancelled_event import SubscriptionCancelledEvent
    from .subscription_charge import SubscriptionCharge
    from .subscription_checkout import SubscriptionCheckout
    from .subscription_created_event import SubscriptionCreatedEvent
    from .subscription_credit import SubscriptionCredit
    from .subscription_credit_grant import SubscriptionCreditGrant
    from .subscription_discount_grant import SubscriptionDiscountGrant
    from .subscription_ended_event import SubscriptionEndedEvent
    from .subscription_entitlement import SubscriptionEntitlement
    from .subscription_entitlement_grant import SubscriptionEntitlementGrant
    from .subscription_entitlement_list import SubscriptionEntitlementList
    from .subscription_grant import SubscriptionGrant
    from .subscription_grant_status import (
        SubscriptionGrantStatus,
        SubscriptionGrantStatusLiteral,
    )
    from .subscription_id import SubscriptionId
    from .subscription_list import SubscriptionList
    from .subscription_minimum_input import (
        SubscriptionMinimumInput,
        SubscriptionMinimumInputParam,
    )
    from .subscription_offer_input import (
        SubscriptionOfferInput,
        SubscriptionOfferInputParam,
    )
    from .subscription_phase_id import SubscriptionPhaseId
    from .subscription_portal import SubscriptionPortal
    from .subscription_portal_input import (
        SubscriptionPortalInput,
        SubscriptionPortalInputParam,
    )
    from .subscription_price_change_applied_event import (
        SubscriptionPriceChangeAppliedEvent,
    )
    from .subscription_price_change_scheduled_event import (
        SubscriptionPriceChangeScheduledEvent,
    )
    from .subscription_price_change_withdrawn_event import (
        SubscriptionPriceChangeWithdrawnEvent,
    )
    from .subscription_price_component_id import SubscriptionPriceComponentId
    from .subscription_ref import SubscriptionRef
    from .subscription_renewal_upcoming_event import SubscriptionRenewalUpcomingEvent
    from .subscription_status import SubscriptionStatus, SubscriptionStatusLiteral
    from .subscription_summary import SubscriptionSummary
    from .subscription_trial import SubscriptionTrial
    from .subscription_trial_ended_event import SubscriptionTrialEndedEvent
    from .subscription_trial_ending_soon_event import SubscriptionTrialEndingSoonEvent
    from .subscription_trial_input import (
        SubscriptionTrialInput,
        SubscriptionTrialInputParam,
    )
    from .subscription_updated_event import SubscriptionUpdatedEvent
    from .switch_without_payment_method import SwitchWithoutPaymentMethod
    from .switch_without_payment_method_input import (
        SwitchWithoutPaymentMethodInput,
        SwitchWithoutPaymentMethodInputParam,
    )
    from .tax_exemption import TaxExemption, TaxExemptionLiteral
    from .tax_status import TaxStatus, TaxStatusLiteral
    from .tenant import Tenant
    from .tenant_environment import TenantEnvironment, TenantEnvironmentLiteral
    from .tenant_id import TenantId
    from .term import Term
    from .term_cancellation import TermCancellation, TermCancellationParam
    from .term_input import TermInput, TermInputParam
    from .termination_fee import TerminationFee, TerminationFeeParam
    from .text_value import TextValue, TextValueParam
    from .tier import Tier, TierParam
    from .tier_mode import TierMode, TierModeLiteral
    from .timeline import Timeline
    from .timeline_change_effect import (
        TimelineChangeEffect,
        TimelineChangeEffectLiteral,
    )
    from .timeline_edit import TimelineEdit, TimelineEditParam
    from .timeline_effect import TimelineEffect
    from .timeline_entry import TimelineEntry
    from .timeline_invoice import TimelineInvoice
    from .timeline_item_id import TimelineItemId
    from .timeline_op import TimelineOp, TimelineOpParam
    from .timeline_op_add_add_on_variant import (
        TimelineOpAddAddOnVariant,
        TimelineOpAddAddOnVariantParam,
    )
    from .timeline_op_add_discount_variant import (
        TimelineOpAddDiscountVariant,
        TimelineOpAddDiscountVariantParam,
    )
    from .timeline_op_remove_variant import (
        TimelineOpRemoveVariant,
        TimelineOpRemoveVariantParam,
    )
    from .timeline_op_set_phases_variant import (
        TimelineOpSetPhasesVariant,
        TimelineOpSetPhasesVariantParam,
    )
    from .timeline_op_set_term_variant import (
        TimelineOpSetTermVariant,
        TimelineOpSetTermVariantParam,
    )
    from .timeline_owner_type import TimelineOwnerType, TimelineOwnerTypeLiteral
    from .timeline_preview import TimelinePreview
    from .timing import Timing, TimingParam
    from .top_up import TopUp
    from .top_up_collection import TopUpCollection, TopUpCollectionLiteral
    from .top_up_status import TopUpStatus, TopUpStatusLiteral
    from .trial_at_end import TrialAtEnd
    from .trial_at_end_input import TrialAtEndInput, TrialAtEndInputParam
    from .trial_awaits_decision import TrialAwaitsDecision, TrialAwaitsDecisionParam
    from .trial_cancels import TrialCancels, TrialCancelsParam
    from .trial_converts import TrialConverts, TrialConvertsParam
    from .trial_end_preview import TrialEndPreview
    from .trial_ended_event_data import TrialEndedEventData
    from .trial_ending_event_data import TrialEndingEventData
    from .trial_list_param import TrialListParam, TrialListParamLiteral
    from .trial_missing_payment_method import TrialMissingPaymentMethod
    from .trial_missing_payment_method_input import (
        TrialMissingPaymentMethodInput,
        TrialMissingPaymentMethodInputParam,
    )
    from .trial_payment_method import TrialPaymentMethod, TrialPaymentMethodLiteral
    from .trial_status import TrialStatus, TrialStatusLiteral
    from .trial_switches import TrialSwitches
    from .trial_switches_input import TrialSwitchesInput, TrialSwitchesInputParam
    from .unattributed_metric_usage import UnattributedMetricUsage
    from .unattributed_usage import UnattributedUsage
    from .unit import Unit, UnitLiteral
    from .unit_conversion import UnitConversion, UnitConversionParam
    from .unit_price import UnitPrice
    from .unlimited_value import UnlimitedValue, UnlimitedValueParam
    from .unmatched import Unmatched, UnmatchedLiteral
    from .until_billing_starts_duration import (
        UntilBillingStartsDuration,
        UntilBillingStartsDurationParam,
    )
    from .upcoming_credit import UpcomingCredit
    from .upcoming_invoice import UpcomingInvoice
    from .upcoming_invoice_change import (
        UpcomingInvoiceChange,
        UpcomingInvoiceChangeLiteral,
    )
    from .update_add_on import UpdateAddOn, UpdateAddOnParam
    from .update_coupon import UpdateCoupon, UpdateCouponParam
    from .update_credit_note import UpdateCreditNote, UpdateCreditNoteParam
    from .update_credit_unit import UpdateCreditUnit, UpdateCreditUnitParam
    from .update_custom_property_definition import (
        UpdateCustomPropertyDefinition,
        UpdateCustomPropertyDefinitionParam,
    )
    from .update_customer import UpdateCustomer, UpdateCustomerParam
    from .update_entitlement_override import (
        UpdateEntitlementOverride,
        UpdateEntitlementOverrideParam,
    )
    from .update_feature import UpdateFeature, UpdateFeatureParam
    from .update_feature_type import UpdateFeatureType, UpdateFeatureTypeParam
    from .update_invoice import UpdateInvoice, UpdateInvoiceParam
    from .update_managed_quantity import (
        UpdateManagedQuantity,
        UpdateManagedQuantityParam,
    )
    from .update_metric import UpdateMetric, UpdateMetricParam
    from .update_offer import UpdateOffer, UpdateOfferParam
    from .update_plan import UpdatePlan, UpdatePlanParam
    from .update_plan_entitlement import (
        UpdatePlanEntitlement,
        UpdatePlanEntitlementParam,
    )
    from .update_product import UpdateProduct, UpdateProductParam
    from .update_product_family import UpdateProductFamily, UpdateProductFamilyParam
    from .update_rate_card import UpdateRateCard, UpdateRateCardParam
    from .update_resource_type import UpdateResourceType, UpdateResourceTypeParam
    from .update_retention_offer import UpdateRetentionOffer, UpdateRetentionOfferParam
    from .update_retention_reason import (
        UpdateRetentionReason,
        UpdateRetentionReasonParam,
    )
    from .update_retention_settings import (
        UpdateRetentionSettings,
        UpdateRetentionSettingsParam,
    )
    from .update_spend_limit import UpdateSpendLimit, UpdateSpendLimitParam
    from .update_subscription import UpdateSubscription, UpdateSubscriptionParam
    from .update_tenant import UpdateTenant, UpdateTenantParam
    from .update_wallet import UpdateWallet, UpdateWalletParam
    from .update_webhook_endpoint import (
        UpdateWebhookEndpoint,
        UpdateWebhookEndpointParam,
    )
    from .usage_amount import UsageAmount
    from .usage_at_zero import UsageAtZero, UsageAtZeroLiteral
    from .usage_costs import UsageCosts
    from .usage_estimate import UsageEstimate
    from .usage_event import UsageEvent
    from .usage_event_list import UsageEventList
    from .usage_group import UsageGroup
    from .usage_report import UsageReport
    from .usage_source import UsageSource, UsageSourceLiteral
    from .usage_window import UsageWindow
    from .value_feature import ValueFeature, ValueFeatureParam
    from .vat_number_status import VatNumberStatus, VatNumberStatusLiteral
    from .version_add_on import VersionAddOn, VersionAddOnParam
    from .version_status import VersionStatus, VersionStatusLiteral
    from .void_event import VoidEvent, VoidEventParam
    from .volume_agreement_id import VolumeAgreementId
    from .volume_agreement_ref import VolumeAgreementRef
    from .volume_model import VolumeModel, VolumeModelParam
    from .wallet import Wallet
    from .wallet_auto_top_up_cap_reached_event import WalletAutoTopUpCapReachedEvent
    from .wallet_auto_top_up_consent_changed_event import (
        WalletAutoTopUpConsentChangedEvent,
    )
    from .wallet_auto_top_up_failed_event import WalletAutoTopUpFailedEvent
    from .wallet_auto_top_up_suspended_event import WalletAutoTopUpSuspendedEvent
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
    from .wallet_list import WalletList
    from .wallet_recovered_event import WalletRecoveredEvent
    from .wallet_recovered_event_data import WalletRecoveredEventData
    from .webhook_delivery import WebhookDelivery
    from .webhook_delivery_id import WebhookDeliveryId
    from .webhook_delivery_list import WebhookDeliveryList
    from .webhook_endpoint import WebhookEndpoint
    from .webhook_endpoint_id import WebhookEndpointId
    from .webhook_endpoint_list import WebhookEndpointList
    from .webhook_event import WebhookEvent
    from .webhook_event_list import WebhookEventList
    from .webhook_header import WebhookHeader
    from .webhook_header_input import WebhookHeaderInput, WebhookHeaderInputParam
    from .webhook_secret import WebhookSecret
    from .when import When, WhenParam
    from .when_type import WhenType, WhenTypeLiteral

_MODULES: _builtins.dict[_builtins.str, _builtins.str] = {
    "AcceptFeatureRequest": "accept_feature_request",
    "AcceptFeatureRequestParam": "accept_feature_request",
    "AcceptQuote": "accept_quote",
    "AcceptQuoteParam": "accept_quote",
    "Acquisition": "acquisition",
    "AcquisitionParam": "acquisition",
    "AcquisitionMotion": "acquisition_motion",
    "AcquisitionMotionLiteral": "acquisition_motion",
    "Activation": "activation",
    "ActivationLiteral": "activation",
    "ActivationCode": "activation_code",
    "ActorKind": "actor_kind",
    "ActorKindLiteral": "actor_kind",
    "AddOn": "add_on",
    "AddOnChanges": "add_on_changes",
    "AddOnChangesParam": "add_on_changes",
    "AddOnEnd": "add_on_end",
    "AddOnEndInput": "add_on_end_input",
    "AddOnEndInputParam": "add_on_end_input",
    "AddOnId": "add_on_id",
    "AddOnKept": "add_on_kept",
    "AddOnKeptParam": "add_on_kept",
    "AddOnList": "add_on_list",
    "AddOnOverride": "add_on_override",
    "AddOnOverrideParam": "add_on_override",
    "AddOnPurchase": "add_on_purchase",
    "AddOnPurchaseParam": "add_on_purchase",
    "AddOnRef": "add_on_ref",
    "AddOnRefParam": "add_on_ref",
    "AddOnRemoved": "add_on_removed",
    "AddOnRemovedParam": "add_on_removed",
    "AddonArchivedEvent": "addon_archived_event",
    "AddonCreatedEvent": "addon_created_event",
    "AddonUpdatedEvent": "addon_updated_event",
    "Address": "address",
    "AddressParam": "address",
    "AdoptionAccount": "adoption_account",
    "AdoptionAccountList": "adoption_account_list",
    "AdoptionMilestone": "adoption_milestone",
    "AfterTrial": "after_trial",
    "Aggregation": "aggregation",
    "AggregationLiteral": "aggregation",
    "AlertId": "alert_id",
    "AlertPeriod": "alert_period",
    "AlertTriggeredEvent": "alert_triggered_event",
    "AlertTriggeredEventData": "alert_triggered_event_data",
    "AmendEvent": "amend_event",
    "AmendEventParam": "amend_event",
    "AmendSubscription": "amend_subscription",
    "AmendSubscriptionParam": "amend_subscription",
    "AmendmentSummary": "amendment_summary",
    "AmountsIn": "amounts_in",
    "AmountsInLiteral": "amounts_in",
    "ApiTokenId": "api_token_id",
    "AppCount": "app_count",
    "AppCountExplain": "app_count_explain",
    "AppliedCoupon": "applied_coupon",
    "AppliedCouponId": "applied_coupon_id",
    "AppliedCouponStatus": "applied_coupon_status",
    "AppliedCouponStatusLiteral": "applied_coupon_status",
    "AppliesTo": "applies_to",
    "AppliesToLiteral": "applies_to",
    "ApplyOffer": "apply_offer",
    "ApplyOfferParam": "apply_offer",
    "AtLimit": "at_limit",
    "AtLimitLiteral": "at_limit",
    "AtZero": "at_zero",
    "AtZeroLiteral": "at_zero",
    "AttributedTo": "attributed_to",
    "AttributedToParam": "attributed_to",
    "AttributionPreview": "attribution_preview",
    "AutoTopUp": "auto_top_up",
    "AutoTopUpCapReachedEventData": "auto_top_up_cap_reached_event_data",
    "AutoTopUpConsentChangedEventData": "auto_top_up_consent_changed_event_data",
    "AutoTopUpFailedEventData": "auto_top_up_failed_event_data",
    "AutoTopUpInput": "auto_top_up_input",
    "AutoTopUpInputParam": "auto_top_up_input",
    "AutoTopUpMethod": "auto_top_up_method",
    "AutoTopUpMethodLiteral": "auto_top_up_method",
    "AutoTopUpStatus": "auto_top_up_status",
    "AutoTopUpStatusLiteral": "auto_top_up_status",
    "AwaitPayment": "await_payment",
    "AwaitPaymentParam": "await_payment",
    "BankTransferPayment": "bank_transfer_payment",
    "BankTransferPaymentParam": "bank_transfer_payment",
    "BillableMetricId": "billable_metric_id",
    "BilledFirst": "billed_first",
    "Billing": "billing",
    "BillingLiteral": "billing",
    "BillingCycleReset": "billing_cycle_reset",
    "BillingCycleResetParam": "billing_cycle_reset",
    "BooleanFeature": "boolean_feature",
    "BooleanFeatureParam": "boolean_feature",
    "Cadence": "cadence",
    "CadenceLiteral": "cadence",
    "CalendarReset": "calendar_reset",
    "CalendarResetParam": "calendar_reset",
    "Caller": "caller",
    "CancelQuote": "cancel_quote",
    "CancelQuoteParam": "cancel_quote",
    "CancelRollout": "cancel_rollout",
    "CancelRolloutParam": "cancel_rollout",
    "CancelSubscription": "cancel_subscription",
    "CancelSubscriptionParam": "cancel_subscription",
    "CancelWithoutPaymentMethod": "cancel_without_payment_method",
    "CancelWithoutPaymentMethodParam": "cancel_without_payment_method",
    "CancellableAnytime": "cancellable_anytime",
    "CancellableAnytimeParam": "cancellable_anytime",
    "CancellableAtTermEnd": "cancellable_at_term_end",
    "CancellableAtTermEndParam": "cancellable_at_term_end",
    "CancellableWithFee": "cancellable_with_fee",
    "CancellableWithFeeParam": "cancellable_with_fee",
    "Cancellation": "cancellation",
    "CancellationConfirmed": "cancellation_confirmed",
    "CancellationReason": "cancellation_reason",
    "CancellationReasonInput": "cancellation_reason_input",
    "CancellationReasonInputParam": "cancellation_reason_input",
    "CancellationReasonRecorded": "cancellation_reason_recorded",
    "CancellationSession": "cancellation_session",
    "CardExtra": "card_extra",
    "CardLevel": "card_level",
    "CardLevels": "card_levels",
    "CardPrice": "card_price",
    "CatalogKey": "catalog_key",
    "CatalogRefInput": "catalog_ref_input",
    "CatalogRefInputParam": "catalog_ref_input",
    "ChangeActor": "change_actor",
    "ChangeActorParam": "change_actor",
    "ChangeCheckout": "change_checkout",
    "ChangeCheckoutInput": "change_checkout_input",
    "ChangeCheckoutInputParam": "change_checkout_input",
    "ChangeLevel": "change_level",
    "ChangeLevelParam": "change_level",
    "ChangePlan": "change_plan",
    "ChangePlanParam": "change_plan",
    "ChangePreview": "change_preview",
    "ChangeQuantity": "change_quantity",
    "ChangeQuantityParam": "change_quantity",
    "ChangeResult": "change_result",
    "ChangeStatus": "change_status",
    "ChangeStatusLiteral": "change_status",
    "Charge": "charge",
    "ChargeParam": "charge",
    "ChargeChanges": "charge_changes",
    "ChargeChangesParam": "charge_changes",
    "ChargeOrigin": "charge_origin",
    "ChargeOriginLiteral": "charge_origin",
    "ChargeOverride": "charge_override",
    "ChargeOverrideParam": "charge_override",
    "ChargePrice": "charge_price",
    "ChargePriceParam": "charge_price",
    "CheckCoupon": "check_coupon",
    "CheckCouponParam": "check_coupon",
    "CheckEntitlement": "check_entitlement",
    "CheckEntitlementParam": "check_entitlement",
    "CheckHint": "check_hint",
    "CheckHintLiteral": "check_hint",
    "CheckLevel": "check_level",
    "CheckReason": "check_reason",
    "CheckReasonLiteral": "check_reason",
    "CheckReasonType": "check_reason_type",
    "CheckReasonTypeLiteral": "check_reason_type",
    "CheckoutAddOn": "checkout_add_on",
    "CheckoutInvoicing": "checkout_invoicing",
    "CheckoutKind": "checkout_kind",
    "CheckoutKindLiteral": "checkout_kind",
    "CheckoutPaymentKeptAsCreditEventData": "checkout_payment_kept_as_credit_event_data",
    "CheckoutSession": "checkout_session",
    "CheckoutSessionId": "checkout_session_id",
    "CheckoutSessionList": "checkout_session_list",
    "CheckoutSessionPaymentKeptAsCreditEvent": "checkout_session_payment_kept_as_credit_event",
    "CheckoutStatus": "checkout_status",
    "CheckoutStatusLiteral": "checkout_status",
    "ConnectedAccount": "connected_account",
    "ConnectedAccountId": "connected_account_id",
    "ConnectedAccountList": "connected_account_list",
    "ConnectionStatus": "connection_status",
    "ConnectionStatusLiteral": "connection_status",
    "ConnectionType": "connection_type",
    "ConnectionTypeLiteral": "connection_type",
    "ContractCharge": "contract_charge",
    "ContractChargeType": "contract_charge_type",
    "ContractChargeTypeLiteral": "contract_charge_type",
    "ContractValue": "contract_value",
    "Contribution": "contribution",
    "ConversionError": "conversion_error",
    "ConvertWithoutPaymentMethod": "convert_without_payment_method",
    "ConvertWithoutPaymentMethodParam": "convert_without_payment_method",
    "CostBucket": "cost_bucket",
    "CostInput": "cost_input",
    "CostInputParam": "cost_input",
    "CountryCode": "country_code",
    "Coupon": "coupon",
    "CouponAppliesTo": "coupon_applies_to",
    "CouponAppliesToParam": "coupon_applies_to",
    "CouponAppliesToPatch": "coupon_applies_to_patch",
    "CouponAppliesToPatchParam": "coupon_applies_to_patch",
    "CouponArchivedEvent": "coupon_archived_event",
    "CouponChargeKind": "coupon_charge_kind",
    "CouponChargeKindLiteral": "coupon_charge_kind",
    "CouponCheck": "coupon_check",
    "CouponCreatedEvent": "coupon_created_event",
    "CouponDiscount": "coupon_discount",
    "CouponDiscountParam": "coupon_discount",
    "CouponEligibility": "coupon_eligibility",
    "CouponEligibilityParam": "coupon_eligibility",
    "CouponId": "coupon_id",
    "CouponList": "coupon_list",
    "CouponPropertyMatch": "coupon_property_match",
    "CouponPropertyMatchParam": "coupon_property_match",
    "CouponRef": "coupon_ref",
    "CouponRefusal": "coupon_refusal",
    "CouponRefusalCode": "coupon_refusal_code",
    "CouponRefusalCodeLiteral": "coupon_refusal_code",
    "CouponRefusalReason": "coupon_refusal_reason",
    "CouponRefusalReasonLiteral": "coupon_refusal_reason",
    "CouponStatus": "coupon_status",
    "CouponStatusLiteral": "coupon_status",
    "CouponUpdatedEvent": "coupon_updated_event",
    "CreateAddOn": "create_add_on",
    "CreateAddOnParam": "create_add_on",
    "CreateCharges": "create_charges",
    "CreateChargesParam": "create_charges",
    "CreateCheckoutSession": "create_checkout_session",
    "CreateCheckoutSessionParam": "create_checkout_session",
    "CreateConnectedAccount": "create_connected_account",
    "CreateConnectedAccountParam": "create_connected_account",
    "CreateCoupon": "create_coupon",
    "CreateCouponParam": "create_coupon",
    "CreateCreditGrant": "create_credit_grant",
    "CreateCreditGrantParam": "create_credit_grant",
    "CreateCreditUnit": "create_credit_unit",
    "CreateCreditUnitParam": "create_credit_unit",
    "CreateCustomPropertyDefinition": "create_custom_property_definition",
    "CreateCustomPropertyDefinitionParam": "create_custom_property_definition",
    "CreateCustomer": "create_customer",
    "CreateCustomerParam": "create_customer",
    "CreateEntitlementOverride": "create_entitlement_override",
    "CreateEntitlementOverrideParam": "create_entitlement_override",
    "CreateFeature": "create_feature",
    "CreateFeatureParam": "create_feature",
    "CreateFeatureRequest": "create_feature_request",
    "CreateFeatureRequestParam": "create_feature_request",
    "CreateFeatureRequestItem": "create_feature_request_item",
    "CreateFeatureRequestItemParam": "create_feature_request_item",
    "CreateInvoice": "create_invoice",
    "CreateInvoiceParam": "create_invoice",
    "CreateLicense": "create_license",
    "CreateLicenseParam": "create_license",
    "CreateManagedQuantity": "create_managed_quantity",
    "CreateManagedQuantityParam": "create_managed_quantity",
    "CreateMetric": "create_metric",
    "CreateMetricParam": "create_metric",
    "CreateOAuthApp": "create_o_auth_app",
    "CreateOAuthAppParam": "create_o_auth_app",
    "CreateOffer": "create_offer",
    "CreateOfferParam": "create_offer",
    "CreateOnboardingLink": "create_onboarding_link",
    "CreateOnboardingLinkParam": "create_onboarding_link",
    "CreatePhase": "create_phase",
    "CreatePhaseParam": "create_phase",
    "CreatePlan": "create_plan",
    "CreatePlanParam": "create_plan",
    "CreatePlanEntitlement": "create_plan_entitlement",
    "CreatePlanEntitlementParam": "create_plan_entitlement",
    "CreatePortalToken": "create_portal_token",
    "CreatePortalTokenParam": "create_portal_token",
    "CreateProduct": "create_product",
    "CreateProductParam": "create_product",
    "CreateProductFamily": "create_product_family",
    "CreateProductFamilyParam": "create_product_family",
    "CreateQuote": "create_quote",
    "CreateQuoteParam": "create_quote",
    "CreateRateCard": "create_rate_card",
    "CreateRateCardParam": "create_rate_card",
    "CreateResourceType": "create_resource_type",
    "CreateResourceTypeParam": "create_resource_type",
    "CreateRetentionOffer": "create_retention_offer",
    "CreateRetentionOfferParam": "create_retention_offer",
    "CreateRetentionReason": "create_retention_reason",
    "CreateRetentionReasonParam": "create_retention_reason",
    "CreateRollout": "create_rollout",
    "CreateRolloutParam": "create_rollout",
    "CreateSpendLimit": "create_spend_limit",
    "CreateSpendLimitParam": "create_spend_limit",
    "CreateSubscription": "create_subscription",
    "CreateSubscriptionParam": "create_subscription",
    "CreateSubscriptionAddOn": "create_subscription_add_on",
    "CreateSubscriptionAddOnParam": "create_subscription_add_on",
    "CreateTopUp": "create_top_up",
    "CreateTopUpParam": "create_top_up",
    "CreateWebhookEndpoint": "create_webhook_endpoint",
    "CreateWebhookEndpointParam": "create_webhook_endpoint",
    "CreatedConnectedAccount": "created_connected_account",
    "CreatedOAuthApp": "created_o_auth_app",
    "CreatedWebhookEndpoint": "created_webhook_endpoint",
    "CreditBalanceExplain": "credit_balance_explain",
    "CreditDiscount": "credit_discount",
    "CreditDiscountParam": "credit_discount",
    "CreditGrant": "credit_grant",
    "CreditGrantParam": "credit_grant",
    "CreditGrantExpiredEvent": "credit_grant_expired_event",
    "CreditGrantExpiredEventData": "credit_grant_expired_event_data",
    "CreditGrantId": "credit_grant_id",
    "CreditGrantUpdatedEvent": "credit_grant_updated_event",
    "CreditGrantUpdatedEventData": "credit_grant_updated_event_data",
    "CreditNote": "credit_note",
    "CreditNoteCreatedEvent": "credit_note_created_event",
    "CreditNoteFinalizedEvent": "credit_note_finalized_event",
    "CreditNoteId": "credit_note_id",
    "CreditNoteList": "credit_note_list",
    "CreditNoteOrigin": "credit_note_origin",
    "CreditNoteOriginLiteral": "credit_note_origin",
    "CreditNoteRef": "credit_note_ref",
    "CreditNoteStatus": "credit_note_status",
    "CreditNoteStatusLiteral": "credit_note_status",
    "CreditNoteType": "credit_note_type",
    "CreditNoteTypeLiteral": "credit_note_type",
    "CreditNoteVoidedEvent": "credit_note_voided_event",
    "CreditOveragePrice": "credit_overage_price",
    "CreditOveragePriceParam": "credit_overage_price",
    "CreditRule": "credit_rule",
    "CreditRuleParam": "credit_rule",
    "CreditScope": "credit_scope",
    "CreditScopeLiteral": "credit_scope",
    "CreditUnit": "credit_unit",
    "CreditUnitId": "credit_unit_id",
    "CreditUnitList": "credit_unit_list",
    "CreditUnitRef": "credit_unit_ref",
    "CreditedLine": "credited_line",
    "CreditedLineParam": "credited_line",
    "CreditedSubLine": "credited_sub_line",
    "CreditedSubLineParam": "credited_sub_line",
    "CreditsLocked": "credits_locked",
    "CreditsLockedLiteral": "credits_locked",
    "CurrentPeriod": "current_period",
    "CustomCardPrice": "custom_card_price",
    "CustomMinimum": "custom_minimum",
    "CustomMinimumParam": "custom_minimum",
    "CustomPropertyConfig": "custom_property_config",
    "CustomPropertyConfigParam": "custom_property_config",
    "CustomPropertyDefinition": "custom_property_definition",
    "CustomPropertyDefinitionId": "custom_property_definition_id",
    "CustomPropertyDefinitionList": "custom_property_definition_list",
    "CustomPropertyEntity": "custom_property_entity",
    "CustomPropertyEntityLiteral": "custom_property_entity",
    "CustomPropertyOption": "custom_property_option",
    "CustomPropertyOptionParam": "custom_property_option",
    "CustomPropertyType": "custom_property_type",
    "CustomPropertyTypeLiteral": "custom_property_type",
    "CustomTaxRate": "custom_tax_rate",
    "CustomTaxRateParam": "custom_tax_rate",
    "CustomTrial": "custom_trial",
    "CustomTrialParam": "custom_trial",
    "Customer": "customer",
    "CustomerActions": "customer_actions",
    "CustomerActionsParam": "customer_actions",
    "CustomerAdoption": "customer_adoption",
    "CustomerAttribution": "customer_attribution",
    "CustomerAttributionParam": "customer_attribution",
    "CustomerCreatedEvent": "customer_created_event",
    "CustomerCreditGrant": "customer_credit_grant",
    "CustomerCreditGrantList": "customer_credit_grant_list",
    "CustomerEntitlement": "customer_entitlement",
    "CustomerEntitlementRead": "customer_entitlement_read",
    "CustomerId": "customer_id",
    "CustomerInvoicing": "customer_invoicing",
    "CustomerInvoicingInput": "customer_invoicing_input",
    "CustomerInvoicingInputParam": "customer_invoicing_input",
    "CustomerKind": "customer_kind",
    "CustomerKindLiteral": "customer_kind",
    "CustomerList": "customer_list",
    "CustomerPaymentMethodId": "customer_payment_method_id",
    "CustomerRef": "customer_ref",
    "CustomerSignalEscalatedEvent": "customer_signal_escalated_event",
    "CustomerSignalEventData": "customer_signal_event_data",
    "CustomerSignalRaisedEvent": "customer_signal_raised_event",
    "CustomerSignalResolvedEvent": "customer_signal_resolved_event",
    "CustomerSignalSummary": "customer_signal_summary",
    "CustomerTax": "customer_tax",
    "CustomerTaxInput": "customer_tax_input",
    "CustomerTaxInputParam": "customer_tax_input",
    "CustomerUpdatedEvent": "customer_updated_event",
    "DatedAddOn": "dated_add_on",
    "DatedDiscount": "dated_discount",
    "Dates": "dates",
    "DaysDuration": "days_duration",
    "DaysDurationParam": "days_duration",
    "DecidingCandidate": "deciding_candidate",
    "DeclineFeatureRequest": "decline_feature_request",
    "DeclineFeatureRequestParam": "decline_feature_request",
    "DefaultReach": "default_reach",
    "DefaultReachLiteral": "default_reach",
    "DeletedInvoice": "deleted_invoice",
    "DeliveryStatus": "delivery_status",
    "DeliveryStatusLiteral": "delivery_status",
    "Denomination": "denomination",
    "DenominationLiteral": "denomination",
    "DenominationInput": "denomination_input",
    "DenominationInputLiteral": "denomination_input",
    "DimensionRate": "dimension_rate",
    "DimensionRateParam": "dimension_rate",
    "DimensionRatesModel": "dimension_rates_model",
    "DimensionRatesModelParam": "dimension_rates_model",
    "Direction": "direction",
    "DirectionLiteral": "direction",
    "DisabledReason": "disabled_reason",
    "DisabledReasonLiteral": "disabled_reason",
    "DiscardReason": "discard_reason",
    "DiscardReasonLiteral": "discard_reason",
    "DiscountValue": "discount_value",
    "DiscountValueParam": "discount_value",
    "Document": "document",
    "DocumentCoupon": "document_coupon",
    "DocumentCustomer": "document_customer",
    "DocumentFiles": "document_files",
    "DocumentLine": "document_line",
    "DocumentTax": "document_tax",
    "DocumentType": "document_type",
    "DocumentTypeLiteral": "document_type",
    "DunningStatus": "dunning_status",
    "DunningStatusLiteral": "dunning_status",
    "DuplicateQuote": "duplicate_quote",
    "DuplicateQuoteParam": "duplicate_quote",
    "Duration": "duration",
    "DurationInput": "duration_input",
    "DurationInputParam": "duration_input",
    "DynamicModel": "dynamic_model",
    "DynamicModelParam": "dynamic_model",
    "EInvoicingStatus": "e_invoicing_status",
    "EInvoicingStatusLiteral": "e_invoicing_status",
    "EarlyTermination": "early_termination",
    "Edition": "edition",
    "EditionLiteral": "edition",
    "ElectronicAddress": "electronic_address",
    "ElectronicAddressParam": "electronic_address",
    "EndTermEarlyInput": "end_term_early_input",
    "EndTermEarlyInputParam": "end_term_early_input",
    "Entitlement": "entitlement",
    "EntitlementAlertEventData": "entitlement_alert_event_data",
    "EntitlementCheck": "entitlement_check",
    "EntitlementEffect": "entitlement_effect",
    "EntitlementEffectLiteral": "entitlement_effect",
    "EntitlementHistory": "entitlement_history",
    "EntitlementId": "entitlement_id",
    "EntitlementInput": "entitlement_input",
    "EntitlementInputParam": "entitlement_input",
    "EntitlementLevel": "entitlement_level",
    "EntitlementLimitReachedEvent": "entitlement_limit_reached_event",
    "EntitlementOverrideEndedEvent": "entitlement_override_ended_event",
    "EntitlementOverrideEndingSoonEvent": "entitlement_override_ending_soon_event",
    "EntitlementOverrideList": "entitlement_override_list",
    "EntitlementOwner": "entitlement_owner",
    "EntitlementOwnerParam": "entitlement_owner",
    "EntitlementSnapshot": "entitlement_snapshot",
    "EntitlementTier": "entitlement_tier",
    "EntitlementTierLiteral": "entitlement_tier",
    "EntitlementUsageThresholdReachedEvent": "entitlement_usage_threshold_reached_event",
    "EntitlementValue": "entitlement_value",
    "EntitlementValueParam": "entitlement_value",
    "EntityActivityId": "entity_activity_id",
    "EstimateUsage": "estimate_usage",
    "EstimateUsageParam": "estimate_usage",
    "EventActor": "event_actor",
    "EventActorType": "event_actor_type",
    "EventActorTypeLiteral": "event_actor_type",
    "EventChange": "event_change",
    "EventCost": "event_cost",
    "EventId": "event_id",
    "EventPropertyValue": "event_property_value",
    "EventType": "event_type",
    "EventTypeLiteral": "event_type",
    "Expiry": "expiry",
    "ExpiryParam": "expiry",
    "ExpiryUnit": "expiry_unit",
    "ExpiryUnitLiteral": "expiry_unit",
    "ExtendTrial": "extend_trial",
    "ExtendTrialParam": "extend_trial",
    "ExternalPayment": "external_payment",
    "ExternalPaymentParam": "external_payment",
    "ExtraKind": "extra_kind",
    "ExtraKindLiteral": "extra_kind",
    "Feature": "feature",
    "FeatureId": "feature_id",
    "FeatureKind": "feature_kind",
    "FeatureKindLiteral": "feature_kind",
    "FeatureList": "feature_list",
    "FeatureRef": "feature_ref",
    "FeatureRefParam": "feature_ref",
    "FeatureRequest": "feature_request",
    "FeatureRequestCreatedEvent": "feature_request_created_event",
    "FeatureRequestGrantInput": "feature_request_grant_input",
    "FeatureRequestGrantInputParam": "feature_request_grant_input",
    "FeatureRequestItem": "feature_request_item",
    "FeatureRequestList": "feature_request_list",
    "FeatureRequestResolvedEvent": "feature_request_resolved_event",
    "FeatureRequestSource": "feature_request_source",
    "FeatureRequestSourceLiteral": "feature_request_source",
    "FeatureRequestStatus": "feature_request_status",
    "FeatureRequestStatusLiteral": "feature_request_status",
    "FeatureStatus": "feature_status",
    "FeatureStatusLiteral": "feature_status",
    "FeatureType": "feature_type",
    "FeatureTypeParam": "feature_type",
    "FeatureValueType": "feature_value_type",
    "FeatureValueTypeLiteral": "feature_value_type",
    "FieldError": "field_error",
    "FieldErrorCode": "field_error_code",
    "FieldErrorCodeLiteral": "field_error_code",
    "Filter": "filter",
    "FilterParam": "filter",
    "FilterOp": "filter_op",
    "FilterOpLiteral": "filter_op",
    "FirstChargeEstimate": "first_charge_estimate",
    "FixedDiscount": "fixed_discount",
    "FixedDiscountParam": "fixed_discount",
    "FixedQuantity": "fixed_quantity",
    "FixedQuantityParam": "fixed_quantity",
    "FixedTerminationFee": "fixed_termination_fee",
    "FixedTerminationFeeParam": "fixed_termination_fee",
    "FixedWindowReset": "fixed_window_reset",
    "FixedWindowResetParam": "fixed_window_reset",
    "FlatModel": "flat_model",
    "FlatModelParam": "flat_model",
    "ForeverDuration": "forever_duration",
    "ForeverDurationParam": "forever_duration",
    "GetPlanVersion": "get_plan_version",
    "GetPlanVersionLiteral": "get_plan_version",
    "GraduatedModel": "graduated_model",
    "GraduatedModelParam": "graduated_model",
    "GrantDates": "grant_dates",
    "GrantKind": "grant_kind",
    "GrantKindLiteral": "grant_kind",
    "GrantLapseReason": "grant_lapse_reason",
    "GrantLapseReasonLiteral": "grant_lapse_reason",
    "GrantSource": "grant_source",
    "GrantSourceLiteral": "grant_source",
    "GrantStatus": "grant_status",
    "GrantStatusLiteral": "grant_status",
    "GrantType": "grant_type",
    "GrantTypeLiteral": "grant_type",
    "GrantedCreditAmount": "granted_credit_amount",
    "GrantedCreditAmountParam": "granted_credit_amount",
    "GrantedCredits": "granted_credits",
    "GrantedCreditsParam": "granted_credits",
    "Granularity": "granularity",
    "GranularityLiteral": "granularity",
    "IncludedBy": "included_by",
    "IncludedByLiteral": "included_by",
    "IngestEvent": "ingest_event",
    "IngestEventParam": "ingest_event",
    "IngestEvents": "ingest_events",
    "IngestEventsParam": "ingest_events",
    "IngestEventsResult": "ingest_events_result",
    "IngestRejection": "ingest_rejection",
    "IngestSegmentEventsCustomer": "ingest_segment_events_customer",
    "IngestSegmentEventsCustomerLiteral": "ingest_segment_events_customer",
    "Invitation": "invitation",
    "Invoice": "invoice",
    "InvoiceAccountingPdfGeneratedEvent": "invoice_accounting_pdf_generated_event",
    "InvoiceClosedEvent": "invoice_closed_event",
    "InvoiceConsolidatedEvent": "invoice_consolidated_event",
    "InvoiceCreatedEvent": "invoice_created_event",
    "InvoiceDeletedEvent": "invoice_deleted_event",
    "InvoiceFinalizeFailedEvent": "invoice_finalize_failed_event",
    "InvoiceFinalizeFailedEventData": "invoice_finalize_failed_event_data",
    "InvoiceFinalizeFailureReason": "invoice_finalize_failure_reason",
    "InvoiceFinalizeFailureReasonLiteral": "invoice_finalize_failure_reason",
    "InvoiceFinalizedEvent": "invoice_finalized_event",
    "InvoiceId": "invoice_id",
    "InvoiceLineInput": "invoice_line_input",
    "InvoiceLineInputParam": "invoice_line_input",
    "InvoiceList": "invoice_list",
    "InvoiceMarkedUncollectibleEvent": "invoice_marked_uncollectible_event",
    "InvoicePaidEvent": "invoice_paid_event",
    "InvoicePayment": "invoice_payment",
    "InvoicePaymentLink": "invoice_payment_link",
    "InvoiceRef": "invoice_ref",
    "InvoiceStatus": "invoice_status",
    "InvoiceStatusLiteral": "invoice_status",
    "InvoiceType": "invoice_type",
    "InvoiceTypeLiteral": "invoice_type",
    "InvoiceVoidedEvent": "invoice_voided_event",
    "InvoicesDuration": "invoices_duration",
    "Invoicing": "invoicing",
    "InvoicingEntity": "invoicing_entity",
    "InvoicingEntityId": "invoicing_entity_id",
    "InvoicingEntityList": "invoicing_entity_list",
    "InvoicingInput": "invoicing_input",
    "InvoicingInputParam": "invoicing_input",
    "InvoicingPatch": "invoicing_patch",
    "InvoicingPatchParam": "invoicing_patch",
    "IssueCreditNote": "issue_credit_note",
    "IssueCreditNoteParam": "issue_credit_note",
    "IssuedLicenseResponse": "issued_license_response",
    "IssuedStatus": "issued_status",
    "IssuedStatusLiteral": "issued_status",
    "JsonValue": "json_value",
    "JsonValueParam": "json_value",
    "LastSet": "last_set",
    "LedgerEntry": "ledger_entry",
    "LedgerEntryId": "ledger_entry_id",
    "LedgerEntryList": "ledger_entry_list",
    "LedgerEntryType": "ledger_entry_type",
    "LedgerEntryTypeLiteral": "ledger_entry_type",
    "LegacyModel": "legacy_model",
    "LegacyModelParam": "legacy_model",
    "Level": "level",
    "LevelParam": "level",
    "LevelExplain": "level_explain",
    "LevelKind": "level_kind",
    "LevelKindLiteral": "level_kind",
    "LevelResource": "level_resource",
    "LevelsModel": "levels_model",
    "LevelsModelParam": "levels_model",
    "LevelsMore": "levels_more",
    "License": "license",
    "LicenseCondition": "license_condition",
    "LicenseConditionLiteral": "license_condition",
    "LicenseDelivery": "license_delivery",
    "LicenseDeliveryLiteral": "license_delivery",
    "LicenseId": "license_id",
    "LicenseList": "license_list",
    "LicenseStatus": "license_status",
    "LicenseStatusLiteral": "license_status",
    "LicensingEndpoints": "licensing_endpoints",
    "LimitCountedBy": "limit_counted_by",
    "LimitCountedByLiteral": "limit_counted_by",
    "LimitFeature": "limit_feature",
    "LimitFeatureParam": "limit_feature",
    "LimitValue": "limit_value",
    "LimitValueParam": "limit_value",
    "LineBilling": "line_billing",
    "LineBillingLiteral": "line_billing",
    "LineCredits": "line_credits",
    "LineKind": "line_kind",
    "LineKindLiteral": "line_kind",
    "Listing": "listing",
    "ListingPatch": "listing_patch",
    "ListingPatchParam": "listing_patch",
    "LitellmIngestResult": "litellm_ingest_result",
    "LitellmRejection": "litellm_rejection",
    "ManagedQuantity": "managed_quantity",
    "ManagedQuantityId": "managed_quantity_id",
    "ManagedQuantityList": "managed_quantity_list",
    "ManagedQuantityRef": "managed_quantity_ref",
    "ManagedQuantityRefParam": "managed_quantity_ref",
    "MarkPaid": "mark_paid",
    "MarkPaidParam": "mark_paid",
    "MeInstance": "me_instance",
    "MeKey": "me_key",
    "MeKeyKind": "me_key_kind",
    "MeKeyKindLiteral": "me_key_kind",
    "MeLicense": "me_license",
    "MeOrganization": "me_organization",
    "MeTenant": "me_tenant",
    "MeteredQuantity": "metered_quantity",
    "MeteredQuantityParam": "metered_quantity",
    "Metric": "metric",
    "MetricArchivedEvent": "metric_archived_event",
    "MetricCreatedEvent": "metric_created_event",
    "MetricFeeEstimate": "metric_fee_estimate",
    "MetricList": "metric_list",
    "MetricMeasure": "metric_measure",
    "MetricMeasureLiteral": "metric_measure",
    "MetricRef": "metric_ref",
    "MetricUpdatedEvent": "metric_updated_event",
    "MetricUsage": "metric_usage",
    "Minimum": "minimum",
    "MinimumParam": "minimum",
    "MinimumOfThePlan": "minimum_of_the_plan",
    "MinimumOfThePlanParam": "minimum_of_the_plan",
    "Money": "money",
    "MonthsDuration": "months_duration",
    "MonthsDurationParam": "months_duration",
    "NamedOffer": "named_offer",
    "NamedOfferParam": "named_offer",
    "NamedRef": "named_ref",
    "NeverReset": "never_reset",
    "NeverResetParam": "never_reset",
    "NewInvoiceStatus": "new_invoice_status",
    "NewInvoiceStatusLiteral": "new_invoice_status",
    "NextInvoiceChange": "next_invoice_change",
    "NoMinimum": "no_minimum",
    "NoMinimumParam": "no_minimum",
    "NoOffer": "no_offer",
    "NoOfferParam": "no_offer",
    "NoTrial": "no_trial",
    "NoTrialParam": "no_trial",
    "NoticeWaiverInput": "notice_waiver_input",
    "NoticeWaiverInputParam": "notice_waiver_input",
    "NotifyCustomer": "notify_customer",
    "NotifyCustomerParam": "notify_customer",
    "NumberValue": "number_value",
    "NumberValueParam": "number_value",
    "OAuthApp": "o_auth_app",
    "OAuthAppId": "o_auth_app_id",
    "OAuthAppList": "o_auth_app_list",
    "OAuthAppSecret": "o_auth_app_secret",
    "OffValue": "off_value",
    "OffValueParam": "off_value",
    "Offer": "offer",
    "OfferAddOnGrant": "offer_add_on_grant",
    "OfferAddOnGrantInput": "offer_add_on_grant_input",
    "OfferAddOnGrantInputParam": "offer_add_on_grant_input",
    "OfferAppliedEvent": "offer_applied_event",
    "OfferAppliedEventData": "offer_applied_event_data",
    "OfferCreditGrant": "offer_credit_grant",
    "OfferCreditGrantInput": "offer_credit_grant_input",
    "OfferCreditGrantInputParam": "offer_credit_grant_input",
    "OfferDiscountGrant": "offer_discount_grant",
    "OfferDiscountGrantInput": "offer_discount_grant_input",
    "OfferDiscountGrantInputParam": "offer_discount_grant_input",
    "OfferEligibility": "offer_eligibility",
    "OfferEligibilityParam": "offer_eligibility",
    "OfferEntitlementGrant": "offer_entitlement_grant",
    "OfferEntitlementGrantInput": "offer_entitlement_grant_input",
    "OfferEntitlementGrantInputParam": "offer_entitlement_grant_input",
    "OfferGrant": "offer_grant",
    "OfferGrantEndReason": "offer_grant_end_reason",
    "OfferGrantEndReasonLiteral": "offer_grant_end_reason",
    "OfferGrantEndedEvent": "offer_grant_ended_event",
    "OfferGrantEndedEventData": "offer_grant_ended_event_data",
    "OfferGrantFrom": "offer_grant_from",
    "OfferGrantFromLiteral": "offer_grant_from",
    "OfferGrantId": "offer_grant_id",
    "OfferGrantInput": "offer_grant_input",
    "OfferGrantInputParam": "offer_grant_input",
    "OfferGrantSource": "offer_grant_source",
    "OfferGrantSourceType": "offer_grant_source_type",
    "OfferGrantSourceTypeLiteral": "offer_grant_source_type",
    "OfferGrantWindow": "offer_grant_window",
    "OfferGrantWindowInput": "offer_grant_window_input",
    "OfferGrantWindowInputParam": "offer_grant_window_input",
    "OfferId": "offer_id",
    "OfferList": "offer_list",
    "OfferOfThePlan": "offer_of_the_plan",
    "OfferOfThePlanParam": "offer_of_the_plan",
    "OfferOncePer": "offer_once_per",
    "OfferOncePerLiteral": "offer_once_per",
    "OfferRef": "offer_ref",
    "OfferTrial": "offer_trial",
    "OfferTrialInput": "offer_trial_input",
    "OfferTrialInputParam": "offer_trial_input",
    "OfferTrialPatch": "offer_trial_patch",
    "OfferTrialPatchParam": "offer_trial_patch",
    "OfferUsedBy": "offer_used_by",
    "OfflineLicense": "offline_license",
    "OnDecrease": "on_decrease",
    "OnDecreaseLiteral": "on_decrease",
    "OnIncrease": "on_increase",
    "OnIncreaseLiteral": "on_increase",
    "OnValue": "on_value",
    "OnValueParam": "on_value",
    "OnboardingLink": "onboarding_link",
    "OnboardingMode": "onboarding_mode",
    "OnboardingModeLiteral": "onboarding_mode",
    "OnlinePaymentMethods": "online_payment_methods",
    "OnlinePaymentMethodsParam": "online_payment_methods",
    "OptionInput": "option_input",
    "OptionInputParam": "option_input",
    "Order": "order",
    "OrderLiteral": "order",
    "OrganizationId": "organization_id",
    "Origin": "origin",
    "OtlpTraces": "otlp_traces",
    "OtlpTracesResponse": "otlp_traces_response",
    "OverrideEndingEventData": "override_ending_event_data",
    "OwnGrant": "own_grant",
    "OwnerType": "owner_type",
    "OwnerTypeLiteral": "owner_type",
    "PackageModel": "package_model",
    "PackageModelParam": "package_model",
    "PageOption": "page_option",
    "PaymentCard": "payment_card",
    "PaymentEventData": "payment_event_data",
    "PaymentFailedEvent": "payment_failed_event",
    "PaymentMethod": "payment_method",
    "PaymentMethodList": "payment_method_list",
    "PaymentMethodOption": "payment_method_option",
    "PaymentMethodOptionList": "payment_method_option_list",
    "PaymentMethodSetup": "payment_method_setup",
    "PaymentMethodSetupInput": "payment_method_setup_input",
    "PaymentMethodSetupInputParam": "payment_method_setup_input",
    "PaymentMethodSetupType": "payment_method_setup_type",
    "PaymentMethodSetupTypeLiteral": "payment_method_setup_type",
    "PaymentMethodType": "payment_method_type",
    "PaymentMethodTypeLiteral": "payment_method_type",
    "PaymentMethods": "payment_methods",
    "PaymentMethodsParam": "payment_methods",
    "PaymentReinstatedEvent": "payment_reinstated_event",
    "PaymentReversedEvent": "payment_reversed_event",
    "PaymentState": "payment_state",
    "PaymentStateLiteral": "payment_state",
    "PaymentStatus": "payment_status",
    "PaymentStatusLiteral": "payment_status",
    "PaymentSucceededEvent": "payment_succeeded_event",
    "PaymentTransactionId": "payment_transaction_id",
    "PaymentType": "payment_type",
    "PaymentTypeLiteral": "payment_type",
    "PendingQuantity": "pending_quantity",
    "PerUnitModel": "per_unit_model",
    "PerUnitModelParam": "per_unit_model",
    "PercentageDiscount": "percentage_discount",
    "PercentageDiscountParam": "percentage_discount",
    "PercentageModel": "percentage_model",
    "PercentageModelParam": "percentage_model",
    "Phase": "phase",
    "PhaseAddOn": "phase_add_on",
    "PhaseAddOnParam": "phase_add_on",
    "PhaseCharge": "phase_charge",
    "PhaseChargeParam": "phase_charge",
    "PhaseCredit": "phase_credit",
    "PhaseCreditParam": "phase_credit",
    "PhaseCreditInput": "phase_credit_input",
    "PhaseCreditInputParam": "phase_credit_input",
    "PhaseDiscount": "phase_discount",
    "PhaseDiscountParam": "phase_discount",
    "PhaseDiscountInput": "phase_discount_input",
    "PhaseDiscountInputParam": "phase_discount_input",
    "PhaseEntitlement": "phase_entitlement",
    "PhaseEntitlementParam": "phase_entitlement",
    "PhaseEntitlementInput": "phase_entitlement_input",
    "PhaseEntitlementInputParam": "phase_entitlement_input",
    "PhaseInput": "phase_input",
    "PhaseInputParam": "phase_input",
    "PhaseMinimum": "phase_minimum",
    "PhaseMinimumParam": "phase_minimum",
    "PhaseMinimumAmountVariant": "phase_minimum_amount_variant",
    "PhaseMinimumAmountVariantParam": "phase_minimum_amount_variant",
    "PhaseMinimumEndedVariant": "phase_minimum_ended_variant",
    "PhaseMinimumEndedVariantParam": "phase_minimum_ended_variant",
    "PhaseMinimumKeptVariant": "phase_minimum_kept_variant",
    "PhaseMinimumKeptVariantParam": "phase_minimum_kept_variant",
    "PhaseNewProduct": "phase_new_product",
    "PhaseNewProductParam": "phase_new_product",
    "PhasePlan": "phase_plan",
    "PhasePlanParam": "phase_plan",
    "PhasePromotion": "phase_promotion",
    "PhasePromotionParam": "phase_promotion",
    "PhasePromotionInput": "phase_promotion_input",
    "PhasePromotionInputParam": "phase_promotion_input",
    "PhaseSeatFloor": "phase_seat_floor",
    "PhaseSeatFloorParam": "phase_seat_floor",
    "Plan": "plan",
    "PlanArchivedEvent": "plan_archived_event",
    "PlanCatalogOffer": "plan_catalog_offer",
    "PlanCatalogOfferParam": "plan_catalog_offer",
    "PlanCreatedEvent": "plan_created_event",
    "PlanDraft": "plan_draft",
    "PlanDraftParam": "plan_draft",
    "PlanEntitlementList": "plan_entitlement_list",
    "PlanId": "plan_id",
    "PlanList": "plan_list",
    "PlanOffer": "plan_offer",
    "PlanOfferInput": "plan_offer_input",
    "PlanOfferInputParam": "plan_offer_input",
    "PlanOption": "plan_option",
    "PlanOwnOffer": "plan_own_offer",
    "PlanOwnOfferParam": "plan_own_offer",
    "PlanPhase": "plan_phase",
    "PlanPhaseParam": "plan_phase",
    "PlanPhasesInput": "plan_phases_input",
    "PlanPhasesInputParam": "plan_phases_input",
    "PlanPublishedEvent": "plan_published_event",
    "PlanRef": "plan_ref",
    "PlanStatus": "plan_status",
    "PlanStatusLiteral": "plan_status",
    "PlanType": "plan_type",
    "PlanTypeLiteral": "plan_type",
    "PlanVersion": "plan_version",
    "PlanVersionList": "plan_version_list",
    "PlanVersionSummary": "plan_version_summary",
    "Policy": "policy",
    "PolicyParam": "policy",
    "PortalAccess": "portal_access",
    "PortalAccessLiteral": "portal_access",
    "PortalActions": "portal_actions",
    "PortalActionsParam": "portal_actions",
    "PortalPolicyId": "portal_policy_id",
    "PortalScope": "portal_scope",
    "PortalScopeLiteral": "portal_scope",
    "PortalToken": "portal_token",
    "PresentedRetentionOffer": "presented_retention_offer",
    "Preset": "preset",
    "PresetLiteral": "preset",
    "PreviewAttribution": "preview_attribution",
    "PreviewAttributionParam": "preview_attribution",
    "PreviewPart": "preview_part",
    "PreviewPartLiteral": "preview_part",
    "PreviousAttributes": "previous_attributes",
    "PriceChange": "price_change",
    "PriceChangeEventData": "price_change_event_data",
    "PriceChangeLine": "price_change_line",
    "PriceChangeList": "price_change_list",
    "PriceComponentId": "price_component_id",
    "PriceCreditUnit": "price_credit_unit",
    "PriceCreditUnitParam": "price_credit_unit",
    "PriceId": "price_id",
    "PriceLineChange": "price_line_change",
    "PriceLineChangeLiteral": "price_line_change",
    "PriceModel": "price_model",
    "PriceModelParam": "price_model",
    "PricingCard": "pricing_card",
    "PricingPage": "pricing_page",
    "Problem": "problem",
    "ProblemCode": "problem_code",
    "ProblemCodeLiteral": "problem_code",
    "Product": "product",
    "ProductArchivedEvent": "product_archived_event",
    "ProductCreatedEvent": "product_created_event",
    "ProductFamily": "product_family",
    "ProductFamilyId": "product_family_id",
    "ProductFamilyList": "product_family_list",
    "ProductFamilyRef": "product_family_ref",
    "ProductId": "product_id",
    "ProductList": "product_list",
    "ProductRef": "product_ref",
    "ProductUpdatedEvent": "product_updated_event",
    "ProjectedInvoice": "projected_invoice",
    "ProjectedLine": "projected_line",
    "ProjectionOut": "projection_out",
    "PutResource": "put_resource",
    "PutResourceParam": "put_resource",
    "Quantity": "quantity",
    "QuantityParam": "quantity",
    "QuantityState": "quantity_state",
    "Quote": "quote",
    "QuoteAcceptedEvent": "quote_accepted_event",
    "QuoteApproval": "quote_approval",
    "QuoteApprovalLiteral": "quote_approval",
    "QuoteCancelledEvent": "quote_cancelled_event",
    "QuoteCharge": "quote_charge",
    "QuoteChargeOrigin": "quote_charge_origin",
    "QuoteChargeOriginLiteral": "quote_charge_origin",
    "QuoteConversionFailedEvent": "quote_conversion_failed_event",
    "QuoteConvertedEvent": "quote_converted_event",
    "QuoteCountersigner": "quote_countersigner",
    "QuoteCountersignerParam": "quote_countersigner",
    "QuoteDeclinedEvent": "quote_declined_event",
    "QuoteEventData": "quote_event_data",
    "QuoteExpiredEvent": "quote_expired_event",
    "QuoteId": "quote_id",
    "QuoteInvoicing": "quote_invoicing",
    "QuoteInvoicingInput": "quote_invoicing_input",
    "QuoteInvoicingInputParam": "quote_invoicing_input",
    "QuoteList": "quote_list",
    "QuoteMinimumInput": "quote_minimum_input",
    "QuoteMinimumInputParam": "quote_minimum_input",
    "QuoteOfferGrants": "quote_offer_grants",
    "QuotePhase": "quote_phase",
    "QuoteRecipient": "quote_recipient",
    "QuoteRecipientParam": "quote_recipient",
    "QuoteRecurringTotal": "quote_recurring_total",
    "QuoteSection": "quote_section",
    "QuoteSectionParam": "quote_section",
    "QuoteSentEvent": "quote_sent_event",
    "QuoteSignature": "quote_signature",
    "QuoteSigners": "quote_signers",
    "QuoteSignersParam": "quote_signers",
    "QuoteStatus": "quote_status",
    "QuoteStatusLiteral": "quote_status",
    "QuoteTerm": "quote_term",
    "QuoteTermParam": "quote_term",
    "QuoteTotals": "quote_totals",
    "QuoteTrial": "quote_trial",
    "QuoteTrialParam": "quote_trial",
    "QuoteTrialAtEnd": "quote_trial_at_end",
    "QuoteTrialAtEndParam": "quote_trial_at_end",
    "QuotedAddOn": "quoted_add_on",
    "Rate": "rate",
    "RateCard": "rate_card",
    "RateCardChange": "rate_card_change",
    "RateCardChangeKind": "rate_card_change_kind",
    "RateCardChangeKindLiteral": "rate_card_change_kind",
    "RateCardChangeList": "rate_card_change_list",
    "RateCardId": "rate_card_id",
    "RateCardList": "rate_card_list",
    "RateCardModel": "rate_card_model",
    "RateCardModelParam": "rate_card_model",
    "RateCardSummary": "rate_card_summary",
    "RateChange": "rate_change",
    "RateInput": "rate_input",
    "RateInputParam": "rate_input",
    "RateRemoval": "rate_removal",
    "RateRemovalParam": "rate_removal",
    "RatesSet": "rates_set",
    "RecordPayment": "record_payment",
    "RecordPaymentParam": "record_payment",
    "Recurrence": "recurrence",
    "RecurrenceLiteral": "recurrence",
    "RecurringAmount": "recurring_amount",
    "RedeemCoupon": "redeem_coupon",
    "RedeemCouponParam": "redeem_coupon",
    "RefundFailedEvent": "refund_failed_event",
    "RefundInput": "refund_input",
    "RefundInputParam": "refund_input",
    "RefundIssuedEvent": "refund_issued_event",
    "RefundMethod": "refund_method",
    "RefundMethodLiteral": "refund_method",
    "RefundSettledEvent": "refund_settled_event",
    "RefundStatus": "refund_status",
    "RefundStatusLiteral": "refund_status",
    "RemainingTermFee": "remaining_term_fee",
    "RemainingTermFeeParam": "remaining_term_fee",
    "RenewalMode": "renewal_mode",
    "RenewalModeLiteral": "renewal_mode",
    "RenewalSource": "renewal_source",
    "RenewalSourceLiteral": "renewal_source",
    "RenewalTerm": "renewal_term",
    "RenewalUpcomingEventData": "renewal_upcoming_event_data",
    "ReorderRetentionReasons": "reorder_retention_reasons",
    "ReorderRetentionReasonsParam": "reorder_retention_reasons",
    "ReportMilestone": "report_milestone",
    "ReportMilestoneParam": "report_milestone",
    "ReportUsage": "report_usage",
    "ReportUsageParam": "report_usage",
    "ReportedMilestone": "reported_milestone",
    "RequestAddOn": "request_add_on",
    "RequestAddOnParam": "request_add_on",
    "RequestFeature": "request_feature",
    "RequestFeatureParam": "request_feature",
    "RequestPlan": "request_plan",
    "RequestPlanParam": "request_plan",
    "RequestProduct": "request_product",
    "RequestProductParam": "request_product",
    "RequestedAddOn": "requested_add_on",
    "RequestedFeature": "requested_feature",
    "RequestedPlan": "requested_plan",
    "RequestedProduct": "requested_product",
    "Reset": "reset",
    "ResetParam": "reset",
    "Resource": "resource",
    "ResourceId": "resource_id",
    "ResourceList": "resource_list",
    "ResourceName": "resource_name",
    "ResourceNameParam": "resource_name",
    "ResourceRef": "resource_ref",
    "ResourceType": "resource_type",
    "ResourceTypeAttribution": "resource_type_attribution",
    "ResourceTypeAttributionParam": "resource_type_attribution",
    "ResourceTypeId": "resource_type_id",
    "ResourceTypeList": "resource_type_list",
    "ResourceTypeRef": "resource_type_ref",
    "RetentionContactRequestedEvent": "retention_contact_requested_event",
    "RetentionContactRequestedEventData": "retention_contact_requested_event_data",
    "RetentionOffer": "retention_offer",
    "RetentionOfferAccepted": "retention_offer_accepted",
    "RetentionOfferDefinition": "retention_offer_definition",
    "RetentionOfferId": "retention_offer_id",
    "RetentionOfferKind": "retention_offer_kind",
    "RetentionOfferKindLiteral": "retention_offer_kind",
    "RetentionOfferKindInput": "retention_offer_kind_input",
    "RetentionOfferKindInputLiteral": "retention_offer_kind_input",
    "RetentionOfferList": "retention_offer_list",
    "RetentionOutcome": "retention_outcome",
    "RetentionOutcomeLiteral": "retention_outcome",
    "RetentionReason": "retention_reason",
    "RetentionReasonId": "retention_reason_id",
    "RetentionReasonList": "retention_reason_list",
    "RetentionSessionCompletedEvent": "retention_session_completed_event",
    "RetentionSessionCompletedEventData": "retention_session_completed_event_data",
    "RetentionSessionId": "retention_session_id",
    "RetentionSettings": "retention_settings",
    "ReversalKind": "reversal_kind",
    "ReversalKindLiteral": "reversal_kind",
    "ReversePayment": "reverse_payment",
    "ReversePaymentParam": "reverse_payment",
    "RevokeLicense": "revoke_license",
    "RevokeLicenseParam": "revoke_license",
    "Rollout": "rollout",
    "RolloutContractCap": "rollout_contract_cap",
    "RolloutContractCapLiteral": "rollout_contract_cap",
    "RolloutCounts": "rollout_counts",
    "RolloutCustomersInput": "rollout_customers_input",
    "RolloutCustomersInputParam": "rollout_customers_input",
    "RolloutKind": "rollout_kind",
    "RolloutKindLiteral": "rollout_kind",
    "RolloutList": "rollout_list",
    "RolloutNegotiatedPrices": "rollout_negotiated_prices",
    "RolloutNegotiatedPricesLiteral": "rollout_negotiated_prices",
    "RolloutReview": "rollout_review",
    "RolloutReviewLiteral": "rollout_review",
    "RolloutReviewDefault": "rollout_review_default",
    "RolloutReviewDefaultLiteral": "rollout_review_default",
    "RolloutSalesLed": "rollout_sales_led",
    "RolloutSalesLedLiteral": "rollout_sales_led",
    "RolloutSegment": "rollout_segment",
    "RolloutSegmentLiteral": "rollout_segment",
    "RolloutSegmentReason": "rollout_segment_reason",
    "RolloutSegmentReasonLiteral": "rollout_segment_reason",
    "RolloutSettings": "rollout_settings",
    "RolloutSettingsInput": "rollout_settings_input",
    "RolloutSettingsInputParam": "rollout_settings_input",
    "RolloutStatus": "rollout_status",
    "RolloutStatusLiteral": "rollout_status",
    "RolloutSubscription": "rollout_subscription",
    "RolloutSubscriptionList": "rollout_subscription_list",
    "RolloutSubscriptionStatus": "rollout_subscription_status",
    "RolloutSubscriptionStatusLiteral": "rollout_subscription_status",
    "RolloutTotal": "rollout_total",
    "RolloutTrack": "rollout_track",
    "RolloutTrackLiteral": "rollout_track",
    "Rollover": "rollover",
    "RolloverParam": "rollover",
    "Rounding": "rounding",
    "RoundingLiteral": "rounding",
    "ScheduleRollout": "schedule_rollout",
    "ScheduleRolloutParam": "schedule_rollout",
    "ScheduledChange": "scheduled_change",
    "ScheduledChangeList": "scheduled_change_list",
    "ScheduledChangeType": "scheduled_change_type",
    "ScheduledChangeTypeLiteral": "scheduled_change_type",
    "ScheduledEventId": "scheduled_event_id",
    "SeatActivation": "seat_activation",
    "SeatActivationLiteral": "seat_activation",
    "SectionPlacement": "section_placement",
    "SectionPlacementLiteral": "section_placement",
    "SegmentContext": "segment_context",
    "SegmentContextParam": "segment_context",
    "SegmentTrackEvent": "segment_track_event",
    "SegmentTrackEventParam": "segment_track_event",
    "SendQuote": "send_quote",
    "SendQuoteParam": "send_quote",
    "SentQuote": "sent_quote",
    "SetRates": "set_rates",
    "SetRatesParam": "set_rates",
    "ShippingAddress": "shipping_address",
    "ShippingAddressParam": "shipping_address",
    "SignOfflineLicense": "sign_offline_license",
    "SignOfflineLicenseParam": "sign_offline_license",
    "SignatureLevel": "signature_level",
    "SignatureLevelLiteral": "signature_level",
    "SignerRole": "signer_role",
    "SignerRoleLiteral": "signer_role",
    "SigningKey": "signing_key",
    "SigningKeyStatus": "signing_key_status",
    "SigningKeyStatusLiteral": "signing_key_status",
    "SigningKeys": "signing_keys",
    "SigningLink": "signing_link",
    "SigningRole": "signing_role",
    "SigningRoleLiteral": "signing_role",
    "SignupInput": "signup_input",
    "SignupInputParam": "signup_input",
    "SlidingWindowReset": "sliding_window_reset",
    "SlidingWindowResetParam": "sliding_window_reset",
    "SnapshotResource": "snapshot_resource",
    "SpendLimit": "spend_limit",
    "SpendLimitAction": "spend_limit_action",
    "SpendLimitActionLiteral": "spend_limit_action",
    "SpendLimitAlertEventData": "spend_limit_alert_event_data",
    "SpendLimitClearedEvent": "spend_limit_cleared_event",
    "SpendLimitId": "spend_limit_id",
    "SpendLimitList": "spend_limit_list",
    "SpendLimitReached": "spend_limit_reached",
    "SpendLimitReachedEvent": "spend_limit_reached_event",
    "SpendLimitSetBy": "spend_limit_set_by",
    "SpendLimitSetByLiteral": "spend_limit_set_by",
    "SpendLimitStatus": "spend_limit_status",
    "SpendLimitStatusLiteral": "spend_limit_status",
    "SpendLimitThresholdReachedEvent": "spend_limit_threshold_reached_event",
    "SubLine": "sub_line",
    "SubLineTier": "sub_line_tier",
    "SubscribedAddOn": "subscribed_add_on",
    "Subscription": "subscription",
    "SubscriptionAddOnGrant": "subscription_add_on_grant",
    "SubscriptionAddOnId": "subscription_add_on_id",
    "SubscriptionCancelledEvent": "subscription_cancelled_event",
    "SubscriptionCharge": "subscription_charge",
    "SubscriptionCheckout": "subscription_checkout",
    "SubscriptionCreatedEvent": "subscription_created_event",
    "SubscriptionCredit": "subscription_credit",
    "SubscriptionCreditGrant": "subscription_credit_grant",
    "SubscriptionDiscountGrant": "subscription_discount_grant",
    "SubscriptionEndedEvent": "subscription_ended_event",
    "SubscriptionEntitlement": "subscription_entitlement",
    "SubscriptionEntitlementGrant": "subscription_entitlement_grant",
    "SubscriptionEntitlementList": "subscription_entitlement_list",
    "SubscriptionGrant": "subscription_grant",
    "SubscriptionGrantStatus": "subscription_grant_status",
    "SubscriptionGrantStatusLiteral": "subscription_grant_status",
    "SubscriptionId": "subscription_id",
    "SubscriptionList": "subscription_list",
    "SubscriptionMinimumInput": "subscription_minimum_input",
    "SubscriptionMinimumInputParam": "subscription_minimum_input",
    "SubscriptionOfferInput": "subscription_offer_input",
    "SubscriptionOfferInputParam": "subscription_offer_input",
    "SubscriptionPhaseId": "subscription_phase_id",
    "SubscriptionPortal": "subscription_portal",
    "SubscriptionPortalInput": "subscription_portal_input",
    "SubscriptionPortalInputParam": "subscription_portal_input",
    "SubscriptionPriceChangeAppliedEvent": "subscription_price_change_applied_event",
    "SubscriptionPriceChangeScheduledEvent": "subscription_price_change_scheduled_event",
    "SubscriptionPriceChangeWithdrawnEvent": "subscription_price_change_withdrawn_event",
    "SubscriptionPriceComponentId": "subscription_price_component_id",
    "SubscriptionRef": "subscription_ref",
    "SubscriptionRenewalUpcomingEvent": "subscription_renewal_upcoming_event",
    "SubscriptionStatus": "subscription_status",
    "SubscriptionStatusLiteral": "subscription_status",
    "SubscriptionSummary": "subscription_summary",
    "SubscriptionTrial": "subscription_trial",
    "SubscriptionTrialEndedEvent": "subscription_trial_ended_event",
    "SubscriptionTrialEndingSoonEvent": "subscription_trial_ending_soon_event",
    "SubscriptionTrialInput": "subscription_trial_input",
    "SubscriptionTrialInputParam": "subscription_trial_input",
    "SubscriptionUpdatedEvent": "subscription_updated_event",
    "SwitchWithoutPaymentMethod": "switch_without_payment_method",
    "SwitchWithoutPaymentMethodInput": "switch_without_payment_method_input",
    "SwitchWithoutPaymentMethodInputParam": "switch_without_payment_method_input",
    "TaxExemption": "tax_exemption",
    "TaxExemptionLiteral": "tax_exemption",
    "TaxStatus": "tax_status",
    "TaxStatusLiteral": "tax_status",
    "Tenant": "tenant",
    "TenantEnvironment": "tenant_environment",
    "TenantEnvironmentLiteral": "tenant_environment",
    "TenantId": "tenant_id",
    "Term": "term",
    "TermCancellation": "term_cancellation",
    "TermCancellationParam": "term_cancellation",
    "TermInput": "term_input",
    "TermInputParam": "term_input",
    "TerminationFee": "termination_fee",
    "TerminationFeeParam": "termination_fee",
    "TextValue": "text_value",
    "TextValueParam": "text_value",
    "Tier": "tier",
    "TierParam": "tier",
    "TierMode": "tier_mode",
    "TierModeLiteral": "tier_mode",
    "Timeline": "timeline",
    "TimelineChangeEffect": "timeline_change_effect",
    "TimelineChangeEffectLiteral": "timeline_change_effect",
    "TimelineEdit": "timeline_edit",
    "TimelineEditParam": "timeline_edit",
    "TimelineEffect": "timeline_effect",
    "TimelineEntry": "timeline_entry",
    "TimelineInvoice": "timeline_invoice",
    "TimelineItemId": "timeline_item_id",
    "TimelineOp": "timeline_op",
    "TimelineOpParam": "timeline_op",
    "TimelineOpAddAddOnVariant": "timeline_op_add_add_on_variant",
    "TimelineOpAddAddOnVariantParam": "timeline_op_add_add_on_variant",
    "TimelineOpAddDiscountVariant": "timeline_op_add_discount_variant",
    "TimelineOpAddDiscountVariantParam": "timeline_op_add_discount_variant",
    "TimelineOpRemoveVariant": "timeline_op_remove_variant",
    "TimelineOpRemoveVariantParam": "timeline_op_remove_variant",
    "TimelineOpSetPhasesVariant": "timeline_op_set_phases_variant",
    "TimelineOpSetPhasesVariantParam": "timeline_op_set_phases_variant",
    "TimelineOpSetTermVariant": "timeline_op_set_term_variant",
    "TimelineOpSetTermVariantParam": "timeline_op_set_term_variant",
    "TimelineOwnerType": "timeline_owner_type",
    "TimelineOwnerTypeLiteral": "timeline_owner_type",
    "TimelinePreview": "timeline_preview",
    "Timing": "timing",
    "TimingParam": "timing",
    "TopUp": "top_up",
    "TopUpCollection": "top_up_collection",
    "TopUpCollectionLiteral": "top_up_collection",
    "TopUpStatus": "top_up_status",
    "TopUpStatusLiteral": "top_up_status",
    "TrialAtEnd": "trial_at_end",
    "TrialAtEndInput": "trial_at_end_input",
    "TrialAtEndInputParam": "trial_at_end_input",
    "TrialAwaitsDecision": "trial_awaits_decision",
    "TrialAwaitsDecisionParam": "trial_awaits_decision",
    "TrialCancels": "trial_cancels",
    "TrialCancelsParam": "trial_cancels",
    "TrialConverts": "trial_converts",
    "TrialConvertsParam": "trial_converts",
    "TrialEndPreview": "trial_end_preview",
    "TrialEndedEventData": "trial_ended_event_data",
    "TrialEndingEventData": "trial_ending_event_data",
    "TrialListParam": "trial_list_param",
    "TrialListParamLiteral": "trial_list_param",
    "TrialMissingPaymentMethod": "trial_missing_payment_method",
    "TrialMissingPaymentMethodInput": "trial_missing_payment_method_input",
    "TrialMissingPaymentMethodInputParam": "trial_missing_payment_method_input",
    "TrialPaymentMethod": "trial_payment_method",
    "TrialPaymentMethodLiteral": "trial_payment_method",
    "TrialStatus": "trial_status",
    "TrialStatusLiteral": "trial_status",
    "TrialSwitches": "trial_switches",
    "TrialSwitchesInput": "trial_switches_input",
    "TrialSwitchesInputParam": "trial_switches_input",
    "UnattributedMetricUsage": "unattributed_metric_usage",
    "UnattributedUsage": "unattributed_usage",
    "Unit": "unit",
    "UnitLiteral": "unit",
    "UnitConversion": "unit_conversion",
    "UnitConversionParam": "unit_conversion",
    "UnitPrice": "unit_price",
    "UnlimitedValue": "unlimited_value",
    "UnlimitedValueParam": "unlimited_value",
    "Unmatched": "unmatched",
    "UnmatchedLiteral": "unmatched",
    "UntilBillingStartsDuration": "until_billing_starts_duration",
    "UntilBillingStartsDurationParam": "until_billing_starts_duration",
    "UpcomingCredit": "upcoming_credit",
    "UpcomingInvoice": "upcoming_invoice",
    "UpcomingInvoiceChange": "upcoming_invoice_change",
    "UpcomingInvoiceChangeLiteral": "upcoming_invoice_change",
    "UpdateAddOn": "update_add_on",
    "UpdateAddOnParam": "update_add_on",
    "UpdateCoupon": "update_coupon",
    "UpdateCouponParam": "update_coupon",
    "UpdateCreditNote": "update_credit_note",
    "UpdateCreditNoteParam": "update_credit_note",
    "UpdateCreditUnit": "update_credit_unit",
    "UpdateCreditUnitParam": "update_credit_unit",
    "UpdateCustomPropertyDefinition": "update_custom_property_definition",
    "UpdateCustomPropertyDefinitionParam": "update_custom_property_definition",
    "UpdateCustomer": "update_customer",
    "UpdateCustomerParam": "update_customer",
    "UpdateEntitlementOverride": "update_entitlement_override",
    "UpdateEntitlementOverrideParam": "update_entitlement_override",
    "UpdateFeature": "update_feature",
    "UpdateFeatureParam": "update_feature",
    "UpdateFeatureType": "update_feature_type",
    "UpdateFeatureTypeParam": "update_feature_type",
    "UpdateInvoice": "update_invoice",
    "UpdateInvoiceParam": "update_invoice",
    "UpdateManagedQuantity": "update_managed_quantity",
    "UpdateManagedQuantityParam": "update_managed_quantity",
    "UpdateMetric": "update_metric",
    "UpdateMetricParam": "update_metric",
    "UpdateOffer": "update_offer",
    "UpdateOfferParam": "update_offer",
    "UpdatePlan": "update_plan",
    "UpdatePlanParam": "update_plan",
    "UpdatePlanEntitlement": "update_plan_entitlement",
    "UpdatePlanEntitlementParam": "update_plan_entitlement",
    "UpdateProduct": "update_product",
    "UpdateProductParam": "update_product",
    "UpdateProductFamily": "update_product_family",
    "UpdateProductFamilyParam": "update_product_family",
    "UpdateRateCard": "update_rate_card",
    "UpdateRateCardParam": "update_rate_card",
    "UpdateResourceType": "update_resource_type",
    "UpdateResourceTypeParam": "update_resource_type",
    "UpdateRetentionOffer": "update_retention_offer",
    "UpdateRetentionOfferParam": "update_retention_offer",
    "UpdateRetentionReason": "update_retention_reason",
    "UpdateRetentionReasonParam": "update_retention_reason",
    "UpdateRetentionSettings": "update_retention_settings",
    "UpdateRetentionSettingsParam": "update_retention_settings",
    "UpdateSpendLimit": "update_spend_limit",
    "UpdateSpendLimitParam": "update_spend_limit",
    "UpdateSubscription": "update_subscription",
    "UpdateSubscriptionParam": "update_subscription",
    "UpdateTenant": "update_tenant",
    "UpdateTenantParam": "update_tenant",
    "UpdateWallet": "update_wallet",
    "UpdateWalletParam": "update_wallet",
    "UpdateWebhookEndpoint": "update_webhook_endpoint",
    "UpdateWebhookEndpointParam": "update_webhook_endpoint",
    "UsageAmount": "usage_amount",
    "UsageAtZero": "usage_at_zero",
    "UsageAtZeroLiteral": "usage_at_zero",
    "UsageCosts": "usage_costs",
    "UsageEstimate": "usage_estimate",
    "UsageEvent": "usage_event",
    "UsageEventList": "usage_event_list",
    "UsageGroup": "usage_group",
    "UsageReport": "usage_report",
    "UsageSource": "usage_source",
    "UsageSourceLiteral": "usage_source",
    "UsageWindow": "usage_window",
    "ValueFeature": "value_feature",
    "ValueFeatureParam": "value_feature",
    "VatNumberStatus": "vat_number_status",
    "VatNumberStatusLiteral": "vat_number_status",
    "VersionAddOn": "version_add_on",
    "VersionAddOnParam": "version_add_on",
    "VersionStatus": "version_status",
    "VersionStatusLiteral": "version_status",
    "VoidEvent": "void_event",
    "VoidEventParam": "void_event",
    "VolumeAgreementId": "volume_agreement_id",
    "VolumeAgreementRef": "volume_agreement_ref",
    "VolumeModel": "volume_model",
    "VolumeModelParam": "volume_model",
    "Wallet": "wallet",
    "WalletAutoTopUpCapReachedEvent": "wallet_auto_top_up_cap_reached_event",
    "WalletAutoTopUpConsentChangedEvent": "wallet_auto_top_up_consent_changed_event",
    "WalletAutoTopUpFailedEvent": "wallet_auto_top_up_failed_event",
    "WalletAutoTopUpSuspendedEvent": "wallet_auto_top_up_suspended_event",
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
    "WalletList": "wallet_list",
    "WalletRecoveredEvent": "wallet_recovered_event",
    "WalletRecoveredEventData": "wallet_recovered_event_data",
    "WebhookDelivery": "webhook_delivery",
    "WebhookDeliveryId": "webhook_delivery_id",
    "WebhookDeliveryList": "webhook_delivery_list",
    "WebhookEndpoint": "webhook_endpoint",
    "WebhookEndpointId": "webhook_endpoint_id",
    "WebhookEndpointList": "webhook_endpoint_list",
    "WebhookEvent": "webhook_event",
    "WebhookEventList": "webhook_event_list",
    "WebhookHeader": "webhook_header",
    "WebhookHeaderInput": "webhook_header_input",
    "WebhookHeaderInputParam": "webhook_header_input",
    "WebhookSecret": "webhook_secret",
    "When": "when",
    "WhenParam": "when",
    "WhenType": "when_type",
    "WhenTypeLiteral": "when_type",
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
    "AcceptFeatureRequest",
    "AcceptFeatureRequestParam",
    "AcceptQuote",
    "AcceptQuoteParam",
    "Acquisition",
    "AcquisitionParam",
    "AcquisitionMotion",
    "AcquisitionMotionLiteral",
    "Activation",
    "ActivationLiteral",
    "ActivationCode",
    "ActorKind",
    "ActorKindLiteral",
    "AddOn",
    "AddOnChanges",
    "AddOnChangesParam",
    "AddOnEnd",
    "AddOnEndInput",
    "AddOnEndInputParam",
    "AddOnId",
    "AddOnKept",
    "AddOnKeptParam",
    "AddOnList",
    "AddOnOverride",
    "AddOnOverrideParam",
    "AddOnPurchase",
    "AddOnPurchaseParam",
    "AddOnRef",
    "AddOnRefParam",
    "AddOnRemoved",
    "AddOnRemovedParam",
    "AddonArchivedEvent",
    "AddonCreatedEvent",
    "AddonUpdatedEvent",
    "Address",
    "AddressParam",
    "AdoptionAccount",
    "AdoptionAccountList",
    "AdoptionMilestone",
    "AfterTrial",
    "Aggregation",
    "AggregationLiteral",
    "AlertId",
    "AlertPeriod",
    "AlertTriggeredEvent",
    "AlertTriggeredEventData",
    "AmendEvent",
    "AmendEventParam",
    "AmendSubscription",
    "AmendSubscriptionParam",
    "AmendmentSummary",
    "AmountsIn",
    "AmountsInLiteral",
    "ApiTokenId",
    "AppCount",
    "AppCountExplain",
    "AppliedCoupon",
    "AppliedCouponId",
    "AppliedCouponStatus",
    "AppliedCouponStatusLiteral",
    "AppliesTo",
    "AppliesToLiteral",
    "ApplyOffer",
    "ApplyOfferParam",
    "AtLimit",
    "AtLimitLiteral",
    "AtZero",
    "AtZeroLiteral",
    "AttributedTo",
    "AttributedToParam",
    "AttributionPreview",
    "AutoTopUp",
    "AutoTopUpCapReachedEventData",
    "AutoTopUpConsentChangedEventData",
    "AutoTopUpFailedEventData",
    "AutoTopUpInput",
    "AutoTopUpInputParam",
    "AutoTopUpMethod",
    "AutoTopUpMethodLiteral",
    "AutoTopUpStatus",
    "AutoTopUpStatusLiteral",
    "AwaitPayment",
    "AwaitPaymentParam",
    "BankTransferPayment",
    "BankTransferPaymentParam",
    "BillableMetricId",
    "BilledFirst",
    "Billing",
    "BillingLiteral",
    "BillingCycleReset",
    "BillingCycleResetParam",
    "BooleanFeature",
    "BooleanFeatureParam",
    "Cadence",
    "CadenceLiteral",
    "CalendarReset",
    "CalendarResetParam",
    "Caller",
    "CancelQuote",
    "CancelQuoteParam",
    "CancelRollout",
    "CancelRolloutParam",
    "CancelSubscription",
    "CancelSubscriptionParam",
    "CancelWithoutPaymentMethod",
    "CancelWithoutPaymentMethodParam",
    "CancellableAnytime",
    "CancellableAnytimeParam",
    "CancellableAtTermEnd",
    "CancellableAtTermEndParam",
    "CancellableWithFee",
    "CancellableWithFeeParam",
    "Cancellation",
    "CancellationConfirmed",
    "CancellationReason",
    "CancellationReasonInput",
    "CancellationReasonInputParam",
    "CancellationReasonRecorded",
    "CancellationSession",
    "CardExtra",
    "CardLevel",
    "CardLevels",
    "CardPrice",
    "CatalogKey",
    "CatalogRefInput",
    "CatalogRefInputParam",
    "ChangeActor",
    "ChangeActorParam",
    "ChangeCheckout",
    "ChangeCheckoutInput",
    "ChangeCheckoutInputParam",
    "ChangeLevel",
    "ChangeLevelParam",
    "ChangePlan",
    "ChangePlanParam",
    "ChangePreview",
    "ChangeQuantity",
    "ChangeQuantityParam",
    "ChangeResult",
    "ChangeStatus",
    "ChangeStatusLiteral",
    "Charge",
    "ChargeParam",
    "ChargeChanges",
    "ChargeChangesParam",
    "ChargeOrigin",
    "ChargeOriginLiteral",
    "ChargeOverride",
    "ChargeOverrideParam",
    "ChargePrice",
    "ChargePriceParam",
    "CheckCoupon",
    "CheckCouponParam",
    "CheckEntitlement",
    "CheckEntitlementParam",
    "CheckHint",
    "CheckHintLiteral",
    "CheckLevel",
    "CheckReason",
    "CheckReasonLiteral",
    "CheckReasonType",
    "CheckReasonTypeLiteral",
    "CheckoutAddOn",
    "CheckoutInvoicing",
    "CheckoutKind",
    "CheckoutKindLiteral",
    "CheckoutPaymentKeptAsCreditEventData",
    "CheckoutSession",
    "CheckoutSessionId",
    "CheckoutSessionList",
    "CheckoutSessionPaymentKeptAsCreditEvent",
    "CheckoutStatus",
    "CheckoutStatusLiteral",
    "ConnectedAccount",
    "ConnectedAccountId",
    "ConnectedAccountList",
    "ConnectionStatus",
    "ConnectionStatusLiteral",
    "ConnectionType",
    "ConnectionTypeLiteral",
    "ContractCharge",
    "ContractChargeType",
    "ContractChargeTypeLiteral",
    "ContractValue",
    "Contribution",
    "ConversionError",
    "ConvertWithoutPaymentMethod",
    "ConvertWithoutPaymentMethodParam",
    "CostBucket",
    "CostInput",
    "CostInputParam",
    "CountryCode",
    "Coupon",
    "CouponAppliesTo",
    "CouponAppliesToParam",
    "CouponAppliesToPatch",
    "CouponAppliesToPatchParam",
    "CouponArchivedEvent",
    "CouponChargeKind",
    "CouponChargeKindLiteral",
    "CouponCheck",
    "CouponCreatedEvent",
    "CouponDiscount",
    "CouponDiscountParam",
    "CouponEligibility",
    "CouponEligibilityParam",
    "CouponId",
    "CouponList",
    "CouponPropertyMatch",
    "CouponPropertyMatchParam",
    "CouponRef",
    "CouponRefusal",
    "CouponRefusalCode",
    "CouponRefusalCodeLiteral",
    "CouponRefusalReason",
    "CouponRefusalReasonLiteral",
    "CouponStatus",
    "CouponStatusLiteral",
    "CouponUpdatedEvent",
    "CreateAddOn",
    "CreateAddOnParam",
    "CreateCharges",
    "CreateChargesParam",
    "CreateCheckoutSession",
    "CreateCheckoutSessionParam",
    "CreateConnectedAccount",
    "CreateConnectedAccountParam",
    "CreateCoupon",
    "CreateCouponParam",
    "CreateCreditGrant",
    "CreateCreditGrantParam",
    "CreateCreditUnit",
    "CreateCreditUnitParam",
    "CreateCustomPropertyDefinition",
    "CreateCustomPropertyDefinitionParam",
    "CreateCustomer",
    "CreateCustomerParam",
    "CreateEntitlementOverride",
    "CreateEntitlementOverrideParam",
    "CreateFeature",
    "CreateFeatureParam",
    "CreateFeatureRequest",
    "CreateFeatureRequestParam",
    "CreateFeatureRequestItem",
    "CreateFeatureRequestItemParam",
    "CreateInvoice",
    "CreateInvoiceParam",
    "CreateLicense",
    "CreateLicenseParam",
    "CreateManagedQuantity",
    "CreateManagedQuantityParam",
    "CreateMetric",
    "CreateMetricParam",
    "CreateOAuthApp",
    "CreateOAuthAppParam",
    "CreateOffer",
    "CreateOfferParam",
    "CreateOnboardingLink",
    "CreateOnboardingLinkParam",
    "CreatePhase",
    "CreatePhaseParam",
    "CreatePlan",
    "CreatePlanParam",
    "CreatePlanEntitlement",
    "CreatePlanEntitlementParam",
    "CreatePortalToken",
    "CreatePortalTokenParam",
    "CreateProduct",
    "CreateProductParam",
    "CreateProductFamily",
    "CreateProductFamilyParam",
    "CreateQuote",
    "CreateQuoteParam",
    "CreateRateCard",
    "CreateRateCardParam",
    "CreateResourceType",
    "CreateResourceTypeParam",
    "CreateRetentionOffer",
    "CreateRetentionOfferParam",
    "CreateRetentionReason",
    "CreateRetentionReasonParam",
    "CreateRollout",
    "CreateRolloutParam",
    "CreateSpendLimit",
    "CreateSpendLimitParam",
    "CreateSubscription",
    "CreateSubscriptionParam",
    "CreateSubscriptionAddOn",
    "CreateSubscriptionAddOnParam",
    "CreateTopUp",
    "CreateTopUpParam",
    "CreateWebhookEndpoint",
    "CreateWebhookEndpointParam",
    "CreatedConnectedAccount",
    "CreatedOAuthApp",
    "CreatedWebhookEndpoint",
    "CreditBalanceExplain",
    "CreditDiscount",
    "CreditDiscountParam",
    "CreditGrant",
    "CreditGrantParam",
    "CreditGrantExpiredEvent",
    "CreditGrantExpiredEventData",
    "CreditGrantId",
    "CreditGrantUpdatedEvent",
    "CreditGrantUpdatedEventData",
    "CreditNote",
    "CreditNoteCreatedEvent",
    "CreditNoteFinalizedEvent",
    "CreditNoteId",
    "CreditNoteList",
    "CreditNoteOrigin",
    "CreditNoteOriginLiteral",
    "CreditNoteRef",
    "CreditNoteStatus",
    "CreditNoteStatusLiteral",
    "CreditNoteType",
    "CreditNoteTypeLiteral",
    "CreditNoteVoidedEvent",
    "CreditOveragePrice",
    "CreditOveragePriceParam",
    "CreditRule",
    "CreditRuleParam",
    "CreditScope",
    "CreditScopeLiteral",
    "CreditUnit",
    "CreditUnitId",
    "CreditUnitList",
    "CreditUnitRef",
    "CreditedLine",
    "CreditedLineParam",
    "CreditedSubLine",
    "CreditedSubLineParam",
    "CreditsLocked",
    "CreditsLockedLiteral",
    "CurrentPeriod",
    "CustomCardPrice",
    "CustomMinimum",
    "CustomMinimumParam",
    "CustomPropertyConfig",
    "CustomPropertyConfigParam",
    "CustomPropertyDefinition",
    "CustomPropertyDefinitionId",
    "CustomPropertyDefinitionList",
    "CustomPropertyEntity",
    "CustomPropertyEntityLiteral",
    "CustomPropertyOption",
    "CustomPropertyOptionParam",
    "CustomPropertyType",
    "CustomPropertyTypeLiteral",
    "CustomTaxRate",
    "CustomTaxRateParam",
    "CustomTrial",
    "CustomTrialParam",
    "Customer",
    "CustomerActions",
    "CustomerActionsParam",
    "CustomerAdoption",
    "CustomerAttribution",
    "CustomerAttributionParam",
    "CustomerCreatedEvent",
    "CustomerCreditGrant",
    "CustomerCreditGrantList",
    "CustomerEntitlement",
    "CustomerEntitlementRead",
    "CustomerId",
    "CustomerInvoicing",
    "CustomerInvoicingInput",
    "CustomerInvoicingInputParam",
    "CustomerKind",
    "CustomerKindLiteral",
    "CustomerList",
    "CustomerPaymentMethodId",
    "CustomerRef",
    "CustomerSignalEscalatedEvent",
    "CustomerSignalEventData",
    "CustomerSignalRaisedEvent",
    "CustomerSignalResolvedEvent",
    "CustomerSignalSummary",
    "CustomerTax",
    "CustomerTaxInput",
    "CustomerTaxInputParam",
    "CustomerUpdatedEvent",
    "DatedAddOn",
    "DatedDiscount",
    "Dates",
    "DaysDuration",
    "DaysDurationParam",
    "DecidingCandidate",
    "DeclineFeatureRequest",
    "DeclineFeatureRequestParam",
    "DefaultReach",
    "DefaultReachLiteral",
    "DeletedInvoice",
    "DeliveryStatus",
    "DeliveryStatusLiteral",
    "Denomination",
    "DenominationLiteral",
    "DenominationInput",
    "DenominationInputLiteral",
    "DimensionRate",
    "DimensionRateParam",
    "DimensionRatesModel",
    "DimensionRatesModelParam",
    "Direction",
    "DirectionLiteral",
    "DisabledReason",
    "DisabledReasonLiteral",
    "DiscardReason",
    "DiscardReasonLiteral",
    "DiscountValue",
    "DiscountValueParam",
    "Document",
    "DocumentCoupon",
    "DocumentCustomer",
    "DocumentFiles",
    "DocumentLine",
    "DocumentTax",
    "DocumentType",
    "DocumentTypeLiteral",
    "DunningStatus",
    "DunningStatusLiteral",
    "DuplicateQuote",
    "DuplicateQuoteParam",
    "Duration",
    "DurationInput",
    "DurationInputParam",
    "DynamicModel",
    "DynamicModelParam",
    "EInvoicingStatus",
    "EInvoicingStatusLiteral",
    "EarlyTermination",
    "Edition",
    "EditionLiteral",
    "ElectronicAddress",
    "ElectronicAddressParam",
    "EndTermEarlyInput",
    "EndTermEarlyInputParam",
    "Entitlement",
    "EntitlementAlertEventData",
    "EntitlementCheck",
    "EntitlementEffect",
    "EntitlementEffectLiteral",
    "EntitlementHistory",
    "EntitlementId",
    "EntitlementInput",
    "EntitlementInputParam",
    "EntitlementLevel",
    "EntitlementLimitReachedEvent",
    "EntitlementOverrideEndedEvent",
    "EntitlementOverrideEndingSoonEvent",
    "EntitlementOverrideList",
    "EntitlementOwner",
    "EntitlementOwnerParam",
    "EntitlementSnapshot",
    "EntitlementTier",
    "EntitlementTierLiteral",
    "EntitlementUsageThresholdReachedEvent",
    "EntitlementValue",
    "EntitlementValueParam",
    "EntityActivityId",
    "EstimateUsage",
    "EstimateUsageParam",
    "EventActor",
    "EventActorType",
    "EventActorTypeLiteral",
    "EventChange",
    "EventCost",
    "EventId",
    "EventPropertyValue",
    "EventType",
    "EventTypeLiteral",
    "Expiry",
    "ExpiryParam",
    "ExpiryUnit",
    "ExpiryUnitLiteral",
    "ExtendTrial",
    "ExtendTrialParam",
    "ExternalPayment",
    "ExternalPaymentParam",
    "ExtraKind",
    "ExtraKindLiteral",
    "Feature",
    "FeatureId",
    "FeatureKind",
    "FeatureKindLiteral",
    "FeatureList",
    "FeatureRef",
    "FeatureRefParam",
    "FeatureRequest",
    "FeatureRequestCreatedEvent",
    "FeatureRequestGrantInput",
    "FeatureRequestGrantInputParam",
    "FeatureRequestItem",
    "FeatureRequestList",
    "FeatureRequestResolvedEvent",
    "FeatureRequestSource",
    "FeatureRequestSourceLiteral",
    "FeatureRequestStatus",
    "FeatureRequestStatusLiteral",
    "FeatureStatus",
    "FeatureStatusLiteral",
    "FeatureType",
    "FeatureTypeParam",
    "FeatureValueType",
    "FeatureValueTypeLiteral",
    "FieldError",
    "FieldErrorCode",
    "FieldErrorCodeLiteral",
    "Filter",
    "FilterParam",
    "FilterOp",
    "FilterOpLiteral",
    "FirstChargeEstimate",
    "FixedDiscount",
    "FixedDiscountParam",
    "FixedQuantity",
    "FixedQuantityParam",
    "FixedTerminationFee",
    "FixedTerminationFeeParam",
    "FixedWindowReset",
    "FixedWindowResetParam",
    "FlatModel",
    "FlatModelParam",
    "ForeverDuration",
    "ForeverDurationParam",
    "GetPlanVersion",
    "GetPlanVersionLiteral",
    "GraduatedModel",
    "GraduatedModelParam",
    "GrantDates",
    "GrantKind",
    "GrantKindLiteral",
    "GrantLapseReason",
    "GrantLapseReasonLiteral",
    "GrantSource",
    "GrantSourceLiteral",
    "GrantStatus",
    "GrantStatusLiteral",
    "GrantType",
    "GrantTypeLiteral",
    "GrantedCreditAmount",
    "GrantedCreditAmountParam",
    "GrantedCredits",
    "GrantedCreditsParam",
    "Granularity",
    "GranularityLiteral",
    "IncludedBy",
    "IncludedByLiteral",
    "IngestEvent",
    "IngestEventParam",
    "IngestEvents",
    "IngestEventsParam",
    "IngestEventsResult",
    "IngestRejection",
    "IngestSegmentEventsCustomer",
    "IngestSegmentEventsCustomerLiteral",
    "Invitation",
    "Invoice",
    "InvoiceAccountingPdfGeneratedEvent",
    "InvoiceClosedEvent",
    "InvoiceConsolidatedEvent",
    "InvoiceCreatedEvent",
    "InvoiceDeletedEvent",
    "InvoiceFinalizeFailedEvent",
    "InvoiceFinalizeFailedEventData",
    "InvoiceFinalizeFailureReason",
    "InvoiceFinalizeFailureReasonLiteral",
    "InvoiceFinalizedEvent",
    "InvoiceId",
    "InvoiceLineInput",
    "InvoiceLineInputParam",
    "InvoiceList",
    "InvoiceMarkedUncollectibleEvent",
    "InvoicePaidEvent",
    "InvoicePayment",
    "InvoicePaymentLink",
    "InvoiceRef",
    "InvoiceStatus",
    "InvoiceStatusLiteral",
    "InvoiceType",
    "InvoiceTypeLiteral",
    "InvoiceVoidedEvent",
    "InvoicesDuration",
    "Invoicing",
    "InvoicingEntity",
    "InvoicingEntityId",
    "InvoicingEntityList",
    "InvoicingInput",
    "InvoicingInputParam",
    "InvoicingPatch",
    "InvoicingPatchParam",
    "IssueCreditNote",
    "IssueCreditNoteParam",
    "IssuedLicenseResponse",
    "IssuedStatus",
    "IssuedStatusLiteral",
    "JsonValue",
    "JsonValueParam",
    "LastSet",
    "LedgerEntry",
    "LedgerEntryId",
    "LedgerEntryList",
    "LedgerEntryType",
    "LedgerEntryTypeLiteral",
    "LegacyModel",
    "LegacyModelParam",
    "Level",
    "LevelParam",
    "LevelExplain",
    "LevelKind",
    "LevelKindLiteral",
    "LevelResource",
    "LevelsModel",
    "LevelsModelParam",
    "LevelsMore",
    "License",
    "LicenseCondition",
    "LicenseConditionLiteral",
    "LicenseDelivery",
    "LicenseDeliveryLiteral",
    "LicenseId",
    "LicenseList",
    "LicenseStatus",
    "LicenseStatusLiteral",
    "LicensingEndpoints",
    "LimitCountedBy",
    "LimitCountedByLiteral",
    "LimitFeature",
    "LimitFeatureParam",
    "LimitValue",
    "LimitValueParam",
    "LineBilling",
    "LineBillingLiteral",
    "LineCredits",
    "LineKind",
    "LineKindLiteral",
    "Listing",
    "ListingPatch",
    "ListingPatchParam",
    "LitellmIngestResult",
    "LitellmRejection",
    "ManagedQuantity",
    "ManagedQuantityId",
    "ManagedQuantityList",
    "ManagedQuantityRef",
    "ManagedQuantityRefParam",
    "MarkPaid",
    "MarkPaidParam",
    "MeInstance",
    "MeKey",
    "MeKeyKind",
    "MeKeyKindLiteral",
    "MeLicense",
    "MeOrganization",
    "MeTenant",
    "MeteredQuantity",
    "MeteredQuantityParam",
    "Metric",
    "MetricArchivedEvent",
    "MetricCreatedEvent",
    "MetricFeeEstimate",
    "MetricList",
    "MetricMeasure",
    "MetricMeasureLiteral",
    "MetricRef",
    "MetricUpdatedEvent",
    "MetricUsage",
    "Minimum",
    "MinimumParam",
    "MinimumOfThePlan",
    "MinimumOfThePlanParam",
    "Money",
    "MonthsDuration",
    "MonthsDurationParam",
    "NamedOffer",
    "NamedOfferParam",
    "NamedRef",
    "NeverReset",
    "NeverResetParam",
    "NewInvoiceStatus",
    "NewInvoiceStatusLiteral",
    "NextInvoiceChange",
    "NoMinimum",
    "NoMinimumParam",
    "NoOffer",
    "NoOfferParam",
    "NoTrial",
    "NoTrialParam",
    "NoticeWaiverInput",
    "NoticeWaiverInputParam",
    "NotifyCustomer",
    "NotifyCustomerParam",
    "NumberValue",
    "NumberValueParam",
    "OAuthApp",
    "OAuthAppId",
    "OAuthAppList",
    "OAuthAppSecret",
    "OffValue",
    "OffValueParam",
    "Offer",
    "OfferAddOnGrant",
    "OfferAddOnGrantInput",
    "OfferAddOnGrantInputParam",
    "OfferAppliedEvent",
    "OfferAppliedEventData",
    "OfferCreditGrant",
    "OfferCreditGrantInput",
    "OfferCreditGrantInputParam",
    "OfferDiscountGrant",
    "OfferDiscountGrantInput",
    "OfferDiscountGrantInputParam",
    "OfferEligibility",
    "OfferEligibilityParam",
    "OfferEntitlementGrant",
    "OfferEntitlementGrantInput",
    "OfferEntitlementGrantInputParam",
    "OfferGrant",
    "OfferGrantEndReason",
    "OfferGrantEndReasonLiteral",
    "OfferGrantEndedEvent",
    "OfferGrantEndedEventData",
    "OfferGrantFrom",
    "OfferGrantFromLiteral",
    "OfferGrantId",
    "OfferGrantInput",
    "OfferGrantInputParam",
    "OfferGrantSource",
    "OfferGrantSourceType",
    "OfferGrantSourceTypeLiteral",
    "OfferGrantWindow",
    "OfferGrantWindowInput",
    "OfferGrantWindowInputParam",
    "OfferId",
    "OfferList",
    "OfferOfThePlan",
    "OfferOfThePlanParam",
    "OfferOncePer",
    "OfferOncePerLiteral",
    "OfferRef",
    "OfferTrial",
    "OfferTrialInput",
    "OfferTrialInputParam",
    "OfferTrialPatch",
    "OfferTrialPatchParam",
    "OfferUsedBy",
    "OfflineLicense",
    "OnDecrease",
    "OnDecreaseLiteral",
    "OnIncrease",
    "OnIncreaseLiteral",
    "OnValue",
    "OnValueParam",
    "OnboardingLink",
    "OnboardingMode",
    "OnboardingModeLiteral",
    "OnlinePaymentMethods",
    "OnlinePaymentMethodsParam",
    "OptionInput",
    "OptionInputParam",
    "Order",
    "OrderLiteral",
    "OrganizationId",
    "Origin",
    "OtlpTraces",
    "OtlpTracesResponse",
    "OverrideEndingEventData",
    "OwnGrant",
    "OwnerType",
    "OwnerTypeLiteral",
    "PackageModel",
    "PackageModelParam",
    "PageOption",
    "PaymentCard",
    "PaymentEventData",
    "PaymentFailedEvent",
    "PaymentMethod",
    "PaymentMethodList",
    "PaymentMethodOption",
    "PaymentMethodOptionList",
    "PaymentMethodSetup",
    "PaymentMethodSetupInput",
    "PaymentMethodSetupInputParam",
    "PaymentMethodSetupType",
    "PaymentMethodSetupTypeLiteral",
    "PaymentMethodType",
    "PaymentMethodTypeLiteral",
    "PaymentMethods",
    "PaymentMethodsParam",
    "PaymentReinstatedEvent",
    "PaymentReversedEvent",
    "PaymentState",
    "PaymentStateLiteral",
    "PaymentStatus",
    "PaymentStatusLiteral",
    "PaymentSucceededEvent",
    "PaymentTransactionId",
    "PaymentType",
    "PaymentTypeLiteral",
    "PendingQuantity",
    "PerUnitModel",
    "PerUnitModelParam",
    "PercentageDiscount",
    "PercentageDiscountParam",
    "PercentageModel",
    "PercentageModelParam",
    "Phase",
    "PhaseAddOn",
    "PhaseAddOnParam",
    "PhaseCharge",
    "PhaseChargeParam",
    "PhaseCredit",
    "PhaseCreditParam",
    "PhaseCreditInput",
    "PhaseCreditInputParam",
    "PhaseDiscount",
    "PhaseDiscountParam",
    "PhaseDiscountInput",
    "PhaseDiscountInputParam",
    "PhaseEntitlement",
    "PhaseEntitlementParam",
    "PhaseEntitlementInput",
    "PhaseEntitlementInputParam",
    "PhaseInput",
    "PhaseInputParam",
    "PhaseMinimum",
    "PhaseMinimumParam",
    "PhaseMinimumAmountVariant",
    "PhaseMinimumAmountVariantParam",
    "PhaseMinimumEndedVariant",
    "PhaseMinimumEndedVariantParam",
    "PhaseMinimumKeptVariant",
    "PhaseMinimumKeptVariantParam",
    "PhaseNewProduct",
    "PhaseNewProductParam",
    "PhasePlan",
    "PhasePlanParam",
    "PhasePromotion",
    "PhasePromotionParam",
    "PhasePromotionInput",
    "PhasePromotionInputParam",
    "PhaseSeatFloor",
    "PhaseSeatFloorParam",
    "Plan",
    "PlanArchivedEvent",
    "PlanCatalogOffer",
    "PlanCatalogOfferParam",
    "PlanCreatedEvent",
    "PlanDraft",
    "PlanDraftParam",
    "PlanEntitlementList",
    "PlanId",
    "PlanList",
    "PlanOffer",
    "PlanOfferInput",
    "PlanOfferInputParam",
    "PlanOption",
    "PlanOwnOffer",
    "PlanOwnOfferParam",
    "PlanPhase",
    "PlanPhaseParam",
    "PlanPhasesInput",
    "PlanPhasesInputParam",
    "PlanPublishedEvent",
    "PlanRef",
    "PlanStatus",
    "PlanStatusLiteral",
    "PlanType",
    "PlanTypeLiteral",
    "PlanVersion",
    "PlanVersionList",
    "PlanVersionSummary",
    "Policy",
    "PolicyParam",
    "PortalAccess",
    "PortalAccessLiteral",
    "PortalActions",
    "PortalActionsParam",
    "PortalPolicyId",
    "PortalScope",
    "PortalScopeLiteral",
    "PortalToken",
    "PresentedRetentionOffer",
    "Preset",
    "PresetLiteral",
    "PreviewAttribution",
    "PreviewAttributionParam",
    "PreviewPart",
    "PreviewPartLiteral",
    "PreviousAttributes",
    "PriceChange",
    "PriceChangeEventData",
    "PriceChangeLine",
    "PriceChangeList",
    "PriceComponentId",
    "PriceCreditUnit",
    "PriceCreditUnitParam",
    "PriceId",
    "PriceLineChange",
    "PriceLineChangeLiteral",
    "PriceModel",
    "PriceModelParam",
    "PricingCard",
    "PricingPage",
    "Problem",
    "ProblemCode",
    "ProblemCodeLiteral",
    "Product",
    "ProductArchivedEvent",
    "ProductCreatedEvent",
    "ProductFamily",
    "ProductFamilyId",
    "ProductFamilyList",
    "ProductFamilyRef",
    "ProductId",
    "ProductList",
    "ProductRef",
    "ProductUpdatedEvent",
    "ProjectedInvoice",
    "ProjectedLine",
    "ProjectionOut",
    "PutResource",
    "PutResourceParam",
    "Quantity",
    "QuantityParam",
    "QuantityState",
    "Quote",
    "QuoteAcceptedEvent",
    "QuoteApproval",
    "QuoteApprovalLiteral",
    "QuoteCancelledEvent",
    "QuoteCharge",
    "QuoteChargeOrigin",
    "QuoteChargeOriginLiteral",
    "QuoteConversionFailedEvent",
    "QuoteConvertedEvent",
    "QuoteCountersigner",
    "QuoteCountersignerParam",
    "QuoteDeclinedEvent",
    "QuoteEventData",
    "QuoteExpiredEvent",
    "QuoteId",
    "QuoteInvoicing",
    "QuoteInvoicingInput",
    "QuoteInvoicingInputParam",
    "QuoteList",
    "QuoteMinimumInput",
    "QuoteMinimumInputParam",
    "QuoteOfferGrants",
    "QuotePhase",
    "QuoteRecipient",
    "QuoteRecipientParam",
    "QuoteRecurringTotal",
    "QuoteSection",
    "QuoteSectionParam",
    "QuoteSentEvent",
    "QuoteSignature",
    "QuoteSigners",
    "QuoteSignersParam",
    "QuoteStatus",
    "QuoteStatusLiteral",
    "QuoteTerm",
    "QuoteTermParam",
    "QuoteTotals",
    "QuoteTrial",
    "QuoteTrialParam",
    "QuoteTrialAtEnd",
    "QuoteTrialAtEndParam",
    "QuotedAddOn",
    "Rate",
    "RateCard",
    "RateCardChange",
    "RateCardChangeKind",
    "RateCardChangeKindLiteral",
    "RateCardChangeList",
    "RateCardId",
    "RateCardList",
    "RateCardModel",
    "RateCardModelParam",
    "RateCardSummary",
    "RateChange",
    "RateInput",
    "RateInputParam",
    "RateRemoval",
    "RateRemovalParam",
    "RatesSet",
    "RecordPayment",
    "RecordPaymentParam",
    "Recurrence",
    "RecurrenceLiteral",
    "RecurringAmount",
    "RedeemCoupon",
    "RedeemCouponParam",
    "RefundFailedEvent",
    "RefundInput",
    "RefundInputParam",
    "RefundIssuedEvent",
    "RefundMethod",
    "RefundMethodLiteral",
    "RefundSettledEvent",
    "RefundStatus",
    "RefundStatusLiteral",
    "RemainingTermFee",
    "RemainingTermFeeParam",
    "RenewalMode",
    "RenewalModeLiteral",
    "RenewalSource",
    "RenewalSourceLiteral",
    "RenewalTerm",
    "RenewalUpcomingEventData",
    "ReorderRetentionReasons",
    "ReorderRetentionReasonsParam",
    "ReportMilestone",
    "ReportMilestoneParam",
    "ReportUsage",
    "ReportUsageParam",
    "ReportedMilestone",
    "RequestAddOn",
    "RequestAddOnParam",
    "RequestFeature",
    "RequestFeatureParam",
    "RequestPlan",
    "RequestPlanParam",
    "RequestProduct",
    "RequestProductParam",
    "RequestedAddOn",
    "RequestedFeature",
    "RequestedPlan",
    "RequestedProduct",
    "Reset",
    "ResetParam",
    "Resource",
    "ResourceId",
    "ResourceList",
    "ResourceName",
    "ResourceNameParam",
    "ResourceRef",
    "ResourceType",
    "ResourceTypeAttribution",
    "ResourceTypeAttributionParam",
    "ResourceTypeId",
    "ResourceTypeList",
    "ResourceTypeRef",
    "RetentionContactRequestedEvent",
    "RetentionContactRequestedEventData",
    "RetentionOffer",
    "RetentionOfferAccepted",
    "RetentionOfferDefinition",
    "RetentionOfferId",
    "RetentionOfferKind",
    "RetentionOfferKindLiteral",
    "RetentionOfferKindInput",
    "RetentionOfferKindInputLiteral",
    "RetentionOfferList",
    "RetentionOutcome",
    "RetentionOutcomeLiteral",
    "RetentionReason",
    "RetentionReasonId",
    "RetentionReasonList",
    "RetentionSessionCompletedEvent",
    "RetentionSessionCompletedEventData",
    "RetentionSessionId",
    "RetentionSettings",
    "ReversalKind",
    "ReversalKindLiteral",
    "ReversePayment",
    "ReversePaymentParam",
    "RevokeLicense",
    "RevokeLicenseParam",
    "Rollout",
    "RolloutContractCap",
    "RolloutContractCapLiteral",
    "RolloutCounts",
    "RolloutCustomersInput",
    "RolloutCustomersInputParam",
    "RolloutKind",
    "RolloutKindLiteral",
    "RolloutList",
    "RolloutNegotiatedPrices",
    "RolloutNegotiatedPricesLiteral",
    "RolloutReview",
    "RolloutReviewLiteral",
    "RolloutReviewDefault",
    "RolloutReviewDefaultLiteral",
    "RolloutSalesLed",
    "RolloutSalesLedLiteral",
    "RolloutSegment",
    "RolloutSegmentLiteral",
    "RolloutSegmentReason",
    "RolloutSegmentReasonLiteral",
    "RolloutSettings",
    "RolloutSettingsInput",
    "RolloutSettingsInputParam",
    "RolloutStatus",
    "RolloutStatusLiteral",
    "RolloutSubscription",
    "RolloutSubscriptionList",
    "RolloutSubscriptionStatus",
    "RolloutSubscriptionStatusLiteral",
    "RolloutTotal",
    "RolloutTrack",
    "RolloutTrackLiteral",
    "Rollover",
    "RolloverParam",
    "Rounding",
    "RoundingLiteral",
    "ScheduleRollout",
    "ScheduleRolloutParam",
    "ScheduledChange",
    "ScheduledChangeList",
    "ScheduledChangeType",
    "ScheduledChangeTypeLiteral",
    "ScheduledEventId",
    "SeatActivation",
    "SeatActivationLiteral",
    "SectionPlacement",
    "SectionPlacementLiteral",
    "SegmentContext",
    "SegmentContextParam",
    "SegmentTrackEvent",
    "SegmentTrackEventParam",
    "SendQuote",
    "SendQuoteParam",
    "SentQuote",
    "SetRates",
    "SetRatesParam",
    "ShippingAddress",
    "ShippingAddressParam",
    "SignOfflineLicense",
    "SignOfflineLicenseParam",
    "SignatureLevel",
    "SignatureLevelLiteral",
    "SignerRole",
    "SignerRoleLiteral",
    "SigningKey",
    "SigningKeyStatus",
    "SigningKeyStatusLiteral",
    "SigningKeys",
    "SigningLink",
    "SigningRole",
    "SigningRoleLiteral",
    "SignupInput",
    "SignupInputParam",
    "SlidingWindowReset",
    "SlidingWindowResetParam",
    "SnapshotResource",
    "SpendLimit",
    "SpendLimitAction",
    "SpendLimitActionLiteral",
    "SpendLimitAlertEventData",
    "SpendLimitClearedEvent",
    "SpendLimitId",
    "SpendLimitList",
    "SpendLimitReached",
    "SpendLimitReachedEvent",
    "SpendLimitSetBy",
    "SpendLimitSetByLiteral",
    "SpendLimitStatus",
    "SpendLimitStatusLiteral",
    "SpendLimitThresholdReachedEvent",
    "SubLine",
    "SubLineTier",
    "SubscribedAddOn",
    "Subscription",
    "SubscriptionAddOnGrant",
    "SubscriptionAddOnId",
    "SubscriptionCancelledEvent",
    "SubscriptionCharge",
    "SubscriptionCheckout",
    "SubscriptionCreatedEvent",
    "SubscriptionCredit",
    "SubscriptionCreditGrant",
    "SubscriptionDiscountGrant",
    "SubscriptionEndedEvent",
    "SubscriptionEntitlement",
    "SubscriptionEntitlementGrant",
    "SubscriptionEntitlementList",
    "SubscriptionGrant",
    "SubscriptionGrantStatus",
    "SubscriptionGrantStatusLiteral",
    "SubscriptionId",
    "SubscriptionList",
    "SubscriptionMinimumInput",
    "SubscriptionMinimumInputParam",
    "SubscriptionOfferInput",
    "SubscriptionOfferInputParam",
    "SubscriptionPhaseId",
    "SubscriptionPortal",
    "SubscriptionPortalInput",
    "SubscriptionPortalInputParam",
    "SubscriptionPriceChangeAppliedEvent",
    "SubscriptionPriceChangeScheduledEvent",
    "SubscriptionPriceChangeWithdrawnEvent",
    "SubscriptionPriceComponentId",
    "SubscriptionRef",
    "SubscriptionRenewalUpcomingEvent",
    "SubscriptionStatus",
    "SubscriptionStatusLiteral",
    "SubscriptionSummary",
    "SubscriptionTrial",
    "SubscriptionTrialEndedEvent",
    "SubscriptionTrialEndingSoonEvent",
    "SubscriptionTrialInput",
    "SubscriptionTrialInputParam",
    "SubscriptionUpdatedEvent",
    "SwitchWithoutPaymentMethod",
    "SwitchWithoutPaymentMethodInput",
    "SwitchWithoutPaymentMethodInputParam",
    "TaxExemption",
    "TaxExemptionLiteral",
    "TaxStatus",
    "TaxStatusLiteral",
    "Tenant",
    "TenantEnvironment",
    "TenantEnvironmentLiteral",
    "TenantId",
    "Term",
    "TermCancellation",
    "TermCancellationParam",
    "TermInput",
    "TermInputParam",
    "TerminationFee",
    "TerminationFeeParam",
    "TextValue",
    "TextValueParam",
    "Tier",
    "TierParam",
    "TierMode",
    "TierModeLiteral",
    "Timeline",
    "TimelineChangeEffect",
    "TimelineChangeEffectLiteral",
    "TimelineEdit",
    "TimelineEditParam",
    "TimelineEffect",
    "TimelineEntry",
    "TimelineInvoice",
    "TimelineItemId",
    "TimelineOp",
    "TimelineOpParam",
    "TimelineOpAddAddOnVariant",
    "TimelineOpAddAddOnVariantParam",
    "TimelineOpAddDiscountVariant",
    "TimelineOpAddDiscountVariantParam",
    "TimelineOpRemoveVariant",
    "TimelineOpRemoveVariantParam",
    "TimelineOpSetPhasesVariant",
    "TimelineOpSetPhasesVariantParam",
    "TimelineOpSetTermVariant",
    "TimelineOpSetTermVariantParam",
    "TimelineOwnerType",
    "TimelineOwnerTypeLiteral",
    "TimelinePreview",
    "Timing",
    "TimingParam",
    "TopUp",
    "TopUpCollection",
    "TopUpCollectionLiteral",
    "TopUpStatus",
    "TopUpStatusLiteral",
    "TrialAtEnd",
    "TrialAtEndInput",
    "TrialAtEndInputParam",
    "TrialAwaitsDecision",
    "TrialAwaitsDecisionParam",
    "TrialCancels",
    "TrialCancelsParam",
    "TrialConverts",
    "TrialConvertsParam",
    "TrialEndPreview",
    "TrialEndedEventData",
    "TrialEndingEventData",
    "TrialListParam",
    "TrialListParamLiteral",
    "TrialMissingPaymentMethod",
    "TrialMissingPaymentMethodInput",
    "TrialMissingPaymentMethodInputParam",
    "TrialPaymentMethod",
    "TrialPaymentMethodLiteral",
    "TrialStatus",
    "TrialStatusLiteral",
    "TrialSwitches",
    "TrialSwitchesInput",
    "TrialSwitchesInputParam",
    "UnattributedMetricUsage",
    "UnattributedUsage",
    "Unit",
    "UnitLiteral",
    "UnitConversion",
    "UnitConversionParam",
    "UnitPrice",
    "UnlimitedValue",
    "UnlimitedValueParam",
    "Unmatched",
    "UnmatchedLiteral",
    "UntilBillingStartsDuration",
    "UntilBillingStartsDurationParam",
    "UpcomingCredit",
    "UpcomingInvoice",
    "UpcomingInvoiceChange",
    "UpcomingInvoiceChangeLiteral",
    "UpdateAddOn",
    "UpdateAddOnParam",
    "UpdateCoupon",
    "UpdateCouponParam",
    "UpdateCreditNote",
    "UpdateCreditNoteParam",
    "UpdateCreditUnit",
    "UpdateCreditUnitParam",
    "UpdateCustomPropertyDefinition",
    "UpdateCustomPropertyDefinitionParam",
    "UpdateCustomer",
    "UpdateCustomerParam",
    "UpdateEntitlementOverride",
    "UpdateEntitlementOverrideParam",
    "UpdateFeature",
    "UpdateFeatureParam",
    "UpdateFeatureType",
    "UpdateFeatureTypeParam",
    "UpdateInvoice",
    "UpdateInvoiceParam",
    "UpdateManagedQuantity",
    "UpdateManagedQuantityParam",
    "UpdateMetric",
    "UpdateMetricParam",
    "UpdateOffer",
    "UpdateOfferParam",
    "UpdatePlan",
    "UpdatePlanParam",
    "UpdatePlanEntitlement",
    "UpdatePlanEntitlementParam",
    "UpdateProduct",
    "UpdateProductParam",
    "UpdateProductFamily",
    "UpdateProductFamilyParam",
    "UpdateRateCard",
    "UpdateRateCardParam",
    "UpdateResourceType",
    "UpdateResourceTypeParam",
    "UpdateRetentionOffer",
    "UpdateRetentionOfferParam",
    "UpdateRetentionReason",
    "UpdateRetentionReasonParam",
    "UpdateRetentionSettings",
    "UpdateRetentionSettingsParam",
    "UpdateSpendLimit",
    "UpdateSpendLimitParam",
    "UpdateSubscription",
    "UpdateSubscriptionParam",
    "UpdateTenant",
    "UpdateTenantParam",
    "UpdateWallet",
    "UpdateWalletParam",
    "UpdateWebhookEndpoint",
    "UpdateWebhookEndpointParam",
    "UsageAmount",
    "UsageAtZero",
    "UsageAtZeroLiteral",
    "UsageCosts",
    "UsageEstimate",
    "UsageEvent",
    "UsageEventList",
    "UsageGroup",
    "UsageReport",
    "UsageSource",
    "UsageSourceLiteral",
    "UsageWindow",
    "ValueFeature",
    "ValueFeatureParam",
    "VatNumberStatus",
    "VatNumberStatusLiteral",
    "VersionAddOn",
    "VersionAddOnParam",
    "VersionStatus",
    "VersionStatusLiteral",
    "VoidEvent",
    "VoidEventParam",
    "VolumeAgreementId",
    "VolumeAgreementRef",
    "VolumeModel",
    "VolumeModelParam",
    "Wallet",
    "WalletAutoTopUpCapReachedEvent",
    "WalletAutoTopUpConsentChangedEvent",
    "WalletAutoTopUpFailedEvent",
    "WalletAutoTopUpSuspendedEvent",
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
    "WalletList",
    "WalletRecoveredEvent",
    "WalletRecoveredEventData",
    "WebhookDelivery",
    "WebhookDeliveryId",
    "WebhookDeliveryList",
    "WebhookEndpoint",
    "WebhookEndpointId",
    "WebhookEndpointList",
    "WebhookEvent",
    "WebhookEventList",
    "WebhookHeader",
    "WebhookHeaderInput",
    "WebhookHeaderInputParam",
    "WebhookSecret",
    "When",
    "WhenParam",
    "WhenType",
    "WhenTypeLiteral",
]
