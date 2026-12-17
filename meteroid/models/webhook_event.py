# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .addon_archived_event import AddonArchivedEvent
from .addon_created_event import AddonCreatedEvent
from .addon_updated_event import AddonUpdatedEvent
from .alert_triggered_event import AlertTriggeredEvent
from .checkout_session_payment_kept_as_credit_event import (
    CheckoutSessionPaymentKeptAsCreditEvent,
)
from .coupon_archived_event import CouponArchivedEvent
from .coupon_created_event import CouponCreatedEvent
from .coupon_updated_event import CouponUpdatedEvent
from .credit_grant_expired_event import CreditGrantExpiredEvent
from .credit_grant_updated_event import CreditGrantUpdatedEvent
from .credit_note_created_event import CreditNoteCreatedEvent
from .credit_note_finalized_event import CreditNoteFinalizedEvent
from .credit_note_voided_event import CreditNoteVoidedEvent
from .customer_created_event import CustomerCreatedEvent
from .customer_signal_escalated_event import CustomerSignalEscalatedEvent
from .customer_signal_raised_event import CustomerSignalRaisedEvent
from .customer_signal_resolved_event import CustomerSignalResolvedEvent
from .customer_updated_event import CustomerUpdatedEvent
from .entitlement_limit_reached_event import EntitlementLimitReachedEvent
from .entitlement_override_ended_event import EntitlementOverrideEndedEvent
from .entitlement_override_ending_soon_event import EntitlementOverrideEndingSoonEvent
from .entitlement_usage_threshold_reached_event import (
    EntitlementUsageThresholdReachedEvent,
)
from .feature_request_created_event import FeatureRequestCreatedEvent
from .feature_request_resolved_event import FeatureRequestResolvedEvent
from .invoice_accounting_pdf_generated_event import InvoiceAccountingPdfGeneratedEvent
from .invoice_closed_event import InvoiceClosedEvent
from .invoice_consolidated_event import InvoiceConsolidatedEvent
from .invoice_created_event import InvoiceCreatedEvent
from .invoice_deleted_event import InvoiceDeletedEvent
from .invoice_finalize_failed_event import InvoiceFinalizeFailedEvent
from .invoice_finalized_event import InvoiceFinalizedEvent
from .invoice_marked_uncollectible_event import InvoiceMarkedUncollectibleEvent
from .invoice_paid_event import InvoicePaidEvent
from .invoice_voided_event import InvoiceVoidedEvent
from .metric_archived_event import MetricArchivedEvent
from .metric_created_event import MetricCreatedEvent
from .metric_updated_event import MetricUpdatedEvent
from .offer_applied_event import OfferAppliedEvent
from .offer_grant_ended_event import OfferGrantEndedEvent
from .payment_failed_event import PaymentFailedEvent
from .payment_reinstated_event import PaymentReinstatedEvent
from .payment_reversed_event import PaymentReversedEvent
from .payment_succeeded_event import PaymentSucceededEvent
from .plan_archived_event import PlanArchivedEvent
from .plan_created_event import PlanCreatedEvent
from .plan_published_event import PlanPublishedEvent
from .product_archived_event import ProductArchivedEvent
from .product_created_event import ProductCreatedEvent
from .product_updated_event import ProductUpdatedEvent
from .quote_accepted_event import QuoteAcceptedEvent
from .quote_cancelled_event import QuoteCancelledEvent
from .quote_conversion_failed_event import QuoteConversionFailedEvent
from .quote_converted_event import QuoteConvertedEvent
from .quote_declined_event import QuoteDeclinedEvent
from .quote_expired_event import QuoteExpiredEvent
from .quote_sent_event import QuoteSentEvent
from .refund_failed_event import RefundFailedEvent
from .refund_issued_event import RefundIssuedEvent
from .refund_settled_event import RefundSettledEvent
from .retention_contact_requested_event import RetentionContactRequestedEvent
from .retention_session_completed_event import RetentionSessionCompletedEvent
from .spend_limit_cleared_event import SpendLimitClearedEvent
from .spend_limit_reached_event import SpendLimitReachedEvent
from .spend_limit_threshold_reached_event import SpendLimitThresholdReachedEvent
from .subscription_cancelled_event import SubscriptionCancelledEvent
from .subscription_created_event import SubscriptionCreatedEvent
from .subscription_ended_event import SubscriptionEndedEvent
from .subscription_price_change_applied_event import SubscriptionPriceChangeAppliedEvent
from .subscription_price_change_scheduled_event import (
    SubscriptionPriceChangeScheduledEvent,
)
from .subscription_price_change_withdrawn_event import (
    SubscriptionPriceChangeWithdrawnEvent,
)
from .subscription_renewal_upcoming_event import SubscriptionRenewalUpcomingEvent
from .subscription_trial_ended_event import SubscriptionTrialEndedEvent
from .subscription_trial_ending_soon_event import SubscriptionTrialEndingSoonEvent
from .subscription_updated_event import SubscriptionUpdatedEvent
from .wallet_auto_top_up_cap_reached_event import WalletAutoTopUpCapReachedEvent
from .wallet_auto_top_up_consent_changed_event import WalletAutoTopUpConsentChangedEvent
from .wallet_auto_top_up_failed_event import WalletAutoTopUpFailedEvent
from .wallet_auto_top_up_suspended_event import WalletAutoTopUpSuspendedEvent
from .wallet_balance_low_event import WalletBalanceLowEvent
from .wallet_credit_recovered_event import WalletCreditRecoveredEvent
from .wallet_credit_unrecovered_event import WalletCreditUnrecoveredEvent
from .wallet_debited_event import WalletDebitedEvent
from .wallet_depleted_event import WalletDepletedEvent
from .wallet_funded_event import WalletFundedEvent
from .wallet_recovered_event import WalletRecoveredEvent

WebhookEvent: t.TypeAlias = t.Annotated[
    AddonArchivedEvent
    | AddonCreatedEvent
    | AddonUpdatedEvent
    | AlertTriggeredEvent
    | CheckoutSessionPaymentKeptAsCreditEvent
    | CouponArchivedEvent
    | CouponCreatedEvent
    | CouponUpdatedEvent
    | CreditGrantExpiredEvent
    | CreditGrantUpdatedEvent
    | CreditNoteCreatedEvent
    | CreditNoteFinalizedEvent
    | CreditNoteVoidedEvent
    | CustomerCreatedEvent
    | CustomerUpdatedEvent
    | CustomerSignalEscalatedEvent
    | CustomerSignalRaisedEvent
    | CustomerSignalResolvedEvent
    | EntitlementLimitReachedEvent
    | EntitlementOverrideEndedEvent
    | EntitlementOverrideEndingSoonEvent
    | EntitlementUsageThresholdReachedEvent
    | FeatureRequestCreatedEvent
    | FeatureRequestResolvedEvent
    | InvoiceAccountingPdfGeneratedEvent
    | InvoiceClosedEvent
    | InvoiceConsolidatedEvent
    | InvoiceCreatedEvent
    | InvoiceDeletedEvent
    | InvoiceFinalizeFailedEvent
    | InvoiceFinalizedEvent
    | InvoiceMarkedUncollectibleEvent
    | InvoicePaidEvent
    | InvoiceVoidedEvent
    | MetricArchivedEvent
    | MetricCreatedEvent
    | MetricUpdatedEvent
    | OfferAppliedEvent
    | OfferGrantEndedEvent
    | PaymentFailedEvent
    | PaymentReinstatedEvent
    | PaymentReversedEvent
    | PaymentSucceededEvent
    | PlanArchivedEvent
    | PlanCreatedEvent
    | PlanPublishedEvent
    | ProductArchivedEvent
    | ProductCreatedEvent
    | ProductUpdatedEvent
    | QuoteAcceptedEvent
    | QuoteCancelledEvent
    | QuoteConversionFailedEvent
    | QuoteConvertedEvent
    | QuoteDeclinedEvent
    | QuoteExpiredEvent
    | QuoteSentEvent
    | RefundFailedEvent
    | RefundIssuedEvent
    | RefundSettledEvent
    | RetentionContactRequestedEvent
    | RetentionSessionCompletedEvent
    | SpendLimitClearedEvent
    | SpendLimitReachedEvent
    | SpendLimitThresholdReachedEvent
    | SubscriptionCancelledEvent
    | SubscriptionCreatedEvent
    | SubscriptionEndedEvent
    | SubscriptionPriceChangeAppliedEvent
    | SubscriptionPriceChangeScheduledEvent
    | SubscriptionPriceChangeWithdrawnEvent
    | SubscriptionRenewalUpcomingEvent
    | SubscriptionTrialEndedEvent
    | SubscriptionTrialEndingSoonEvent
    | SubscriptionUpdatedEvent
    | WalletAutoTopUpCapReachedEvent
    | WalletAutoTopUpConsentChangedEvent
    | WalletAutoTopUpFailedEvent
    | WalletAutoTopUpSuspendedEvent
    | WalletBalanceLowEvent
    | WalletCreditRecoveredEvent
    | WalletCreditUnrecoveredEvent
    | WalletDebitedEvent
    | WalletDepletedEvent
    | WalletFundedEvent
    | WalletRecoveredEvent
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "addon.archived": AddonArchivedEvent,
            "addon.created": AddonCreatedEvent,
            "addon.updated": AddonUpdatedEvent,
            "alert.triggered": AlertTriggeredEvent,
            "checkout_session.payment_kept_as_credit": CheckoutSessionPaymentKeptAsCreditEvent,
            "coupon.archived": CouponArchivedEvent,
            "coupon.created": CouponCreatedEvent,
            "coupon.updated": CouponUpdatedEvent,
            "credit_grant.expired": CreditGrantExpiredEvent,
            "credit_grant.updated": CreditGrantUpdatedEvent,
            "credit_note.created": CreditNoteCreatedEvent,
            "credit_note.finalized": CreditNoteFinalizedEvent,
            "credit_note.voided": CreditNoteVoidedEvent,
            "customer.created": CustomerCreatedEvent,
            "customer.updated": CustomerUpdatedEvent,
            "customer_signal.escalated": CustomerSignalEscalatedEvent,
            "customer_signal.raised": CustomerSignalRaisedEvent,
            "customer_signal.resolved": CustomerSignalResolvedEvent,
            "entitlement.limit_reached": EntitlementLimitReachedEvent,
            "entitlement.override_ended": EntitlementOverrideEndedEvent,
            "entitlement.override_ending_soon": EntitlementOverrideEndingSoonEvent,
            "entitlement.usage_threshold_reached": EntitlementUsageThresholdReachedEvent,
            "feature_request.created": FeatureRequestCreatedEvent,
            "feature_request.resolved": FeatureRequestResolvedEvent,
            "invoice.accounting_pdf_generated": InvoiceAccountingPdfGeneratedEvent,
            "invoice.closed": InvoiceClosedEvent,
            "invoice.consolidated": InvoiceConsolidatedEvent,
            "invoice.created": InvoiceCreatedEvent,
            "invoice.deleted": InvoiceDeletedEvent,
            "invoice.finalize_failed": InvoiceFinalizeFailedEvent,
            "invoice.finalized": InvoiceFinalizedEvent,
            "invoice.marked_uncollectible": InvoiceMarkedUncollectibleEvent,
            "invoice.paid": InvoicePaidEvent,
            "invoice.voided": InvoiceVoidedEvent,
            "metric.archived": MetricArchivedEvent,
            "metric.created": MetricCreatedEvent,
            "metric.updated": MetricUpdatedEvent,
            "offer.applied": OfferAppliedEvent,
            "offer.grant_ended": OfferGrantEndedEvent,
            "payment.failed": PaymentFailedEvent,
            "payment.reinstated": PaymentReinstatedEvent,
            "payment.reversed": PaymentReversedEvent,
            "payment.succeeded": PaymentSucceededEvent,
            "plan.archived": PlanArchivedEvent,
            "plan.created": PlanCreatedEvent,
            "plan.published": PlanPublishedEvent,
            "product.archived": ProductArchivedEvent,
            "product.created": ProductCreatedEvent,
            "product.updated": ProductUpdatedEvent,
            "quote.accepted": QuoteAcceptedEvent,
            "quote.cancelled": QuoteCancelledEvent,
            "quote.conversion_failed": QuoteConversionFailedEvent,
            "quote.converted": QuoteConvertedEvent,
            "quote.declined": QuoteDeclinedEvent,
            "quote.expired": QuoteExpiredEvent,
            "quote.sent": QuoteSentEvent,
            "refund.failed": RefundFailedEvent,
            "refund.issued": RefundIssuedEvent,
            "refund.settled": RefundSettledEvent,
            "retention.contact_requested": RetentionContactRequestedEvent,
            "retention.session_completed": RetentionSessionCompletedEvent,
            "spend_limit.cleared": SpendLimitClearedEvent,
            "spend_limit.reached": SpendLimitReachedEvent,
            "spend_limit.threshold_reached": SpendLimitThresholdReachedEvent,
            "subscription.cancelled": SubscriptionCancelledEvent,
            "subscription.created": SubscriptionCreatedEvent,
            "subscription.ended": SubscriptionEndedEvent,
            "subscription.price_change.applied": SubscriptionPriceChangeAppliedEvent,
            "subscription.price_change.scheduled": SubscriptionPriceChangeScheduledEvent,
            "subscription.price_change.withdrawn": SubscriptionPriceChangeWithdrawnEvent,
            "subscription.renewal_upcoming": SubscriptionRenewalUpcomingEvent,
            "subscription.trial_ended": SubscriptionTrialEndedEvent,
            "subscription.trial_ending_soon": SubscriptionTrialEndingSoonEvent,
            "subscription.updated": SubscriptionUpdatedEvent,
            "wallet.auto_top_up_cap_reached": WalletAutoTopUpCapReachedEvent,
            "wallet.auto_top_up_consent_changed": WalletAutoTopUpConsentChangedEvent,
            "wallet.auto_top_up_failed": WalletAutoTopUpFailedEvent,
            "wallet.auto_top_up_suspended": WalletAutoTopUpSuspendedEvent,
            "wallet.balance_low": WalletBalanceLowEvent,
            "wallet.credit_recovered": WalletCreditRecoveredEvent,
            "wallet.credit_unrecovered": WalletCreditUnrecoveredEvent,
            "wallet.debited": WalletDebitedEvent,
            "wallet.depleted": WalletDepletedEvent,
            "wallet.funded": WalletFundedEvent,
            "wallet.recovered": WalletRecoveredEvent,
        },
    ),
]
"""Any event's payload, told apart by its `type`: what an endpoint receives, whichever event types it subscribes to.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""
