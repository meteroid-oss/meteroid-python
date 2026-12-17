# this file is @generated
import typing as t

from ..serialization import StrEnum


class EventType(StrEnum):
    """An event type, as a payload's `type` names it: the resource and what happened to it
    (`invoice.paid`)."""

    METRIC_CREATED = "metric.created"
    CUSTOMER_CREATED = "customer.created"
    CUSTOMER_UPDATED = "customer.updated"
    SUBSCRIPTION_CREATED = "subscription.created"
    SUBSCRIPTION_UPDATED = "subscription.updated"
    SUBSCRIPTION_CANCELLED = "subscription.cancelled"
    SUBSCRIPTION_ENDED = "subscription.ended"
    INVOICE_CREATED = "invoice.created"
    INVOICE_FINALIZED = "invoice.finalized"
    INVOICE_PAID = "invoice.paid"
    INVOICE_VOIDED = "invoice.voided"
    INVOICE_CLOSED = "invoice.closed"
    INVOICE_MARKED_UNCOLLECTIBLE = "invoice.marked_uncollectible"
    INVOICE_CONSOLIDATED = "invoice.consolidated"
    INVOICE_DELETED = "invoice.deleted"
    INVOICE_ACCOUNTING_PDF_GENERATED = "invoice.accounting_pdf_generated"
    QUOTE_ACCEPTED = "quote.accepted"
    QUOTE_CONVERTED = "quote.converted"
    QUOTE_SENT = "quote.sent"
    QUOTE_DECLINED = "quote.declined"
    QUOTE_CANCELLED = "quote.cancelled"
    QUOTE_EXPIRED = "quote.expired"
    QUOTE_CONVERSION_FAILED = "quote.conversion_failed"
    CREDIT_NOTE_CREATED = "credit_note.created"
    CREDIT_NOTE_FINALIZED = "credit_note.finalized"
    CREDIT_NOTE_VOIDED = "credit_note.voided"
    PLAN_CREATED = "plan.created"
    PLAN_PUBLISHED = "plan.published"
    PLAN_ARCHIVED = "plan.archived"
    PRODUCT_CREATED = "product.created"
    PRODUCT_UPDATED = "product.updated"
    PRODUCT_ARCHIVED = "product.archived"
    METRIC_UPDATED = "metric.updated"
    METRIC_ARCHIVED = "metric.archived"
    COUPON_CREATED = "coupon.created"
    COUPON_UPDATED = "coupon.updated"
    COUPON_ARCHIVED = "coupon.archived"
    ADDON_CREATED = "addon.created"
    ADDON_UPDATED = "addon.updated"
    ADDON_ARCHIVED = "addon.archived"
    REFUND_ISSUED = "refund.issued"
    REFUND_SETTLED = "refund.settled"
    REFUND_FAILED = "refund.failed"
    PAYMENT_REVERSED = "payment.reversed"
    PAYMENT_REINSTATED = "payment.reinstated"
    PAYMENT_FAILED = "payment.failed"
    PAYMENT_SUCCEEDED = "payment.succeeded"
    WALLET_FUNDED = "wallet.funded"
    WALLET_DEBITED = "wallet.debited"
    WALLET_BALANCE_LOW = "wallet.balance_low"
    WALLET_CREDIT_UNRECOVERED = "wallet.credit_unrecovered"
    WALLET_CREDIT_RECOVERED = "wallet.credit_recovered"
    WALLET_AUTO_TOP_UP_FAILED = "wallet.auto_top_up_failed"
    WALLET_AUTO_TOP_UP_SUSPENDED = "wallet.auto_top_up_suspended"
    WALLET_AUTO_TOP_UP_CONSENT_CHANGED = "wallet.auto_top_up_consent_changed"
    WALLET_DEPLETED = "wallet.depleted"
    WALLET_RECOVERED = "wallet.recovered"
    WALLET_AUTO_TOP_UP_CAP_REACHED = "wallet.auto_top_up_cap_reached"
    CREDIT_GRANT_EXPIRED = "credit_grant.expired"
    CREDIT_GRANT_UPDATED = "credit_grant.updated"
    ENTITLEMENT_USAGE_THRESHOLD_REACHED = "entitlement.usage_threshold_reached"
    ENTITLEMENT_LIMIT_REACHED = "entitlement.limit_reached"
    SPEND_LIMIT_THRESHOLD_REACHED = "spend_limit.threshold_reached"
    SPEND_LIMIT_REACHED = "spend_limit.reached"
    SPEND_LIMIT_CLEARED = "spend_limit.cleared"
    CHECKOUT_SESSION_PAYMENT_KEPT_AS_CREDIT = "checkout_session.payment_kept_as_credit"
    RETENTION_SESSION_COMPLETED = "retention.session_completed"
    RETENTION_CONTACT_REQUESTED = "retention.contact_requested"
    FEATURE_REQUEST_CREATED = "feature_request.created"
    FEATURE_REQUEST_RESOLVED = "feature_request.resolved"
    ALERT_TRIGGERED = "alert.triggered"
    SUBSCRIPTION_RENEWAL_UPCOMING = "subscription.renewal_upcoming"
    INVOICE_FINALIZE_FAILED = "invoice.finalize_failed"
    ENTITLEMENT_OVERRIDE_ENDING_SOON = "entitlement.override_ending_soon"
    ENTITLEMENT_OVERRIDE_ENDED = "entitlement.override_ended"
    SUBSCRIPTION_TRIAL_ENDING_SOON = "subscription.trial_ending_soon"
    CUSTOMER_SIGNAL_RAISED = "customer_signal.raised"
    CUSTOMER_SIGNAL_ESCALATED = "customer_signal.escalated"
    CUSTOMER_SIGNAL_RESOLVED = "customer_signal.resolved"
    SUBSCRIPTION_TRIAL_ENDED = "subscription.trial_ended"
    OFFER_APPLIED = "offer.applied"
    OFFER_GRANT_ENDED = "offer.grant_ended"
    SUBSCRIPTION_PRICE_CHANGE_SCHEDULED = "subscription.price_change.scheduled"
    SUBSCRIPTION_PRICE_CHANGE_APPLIED = "subscription.price_change.applied"
    SUBSCRIPTION_PRICE_CHANGE_WITHDRAWN = "subscription.price_change.withdrawn"


EventTypeLiteral: t.TypeAlias = t.Literal[
    "metric.created",
    "customer.created",
    "customer.updated",
    "subscription.created",
    "subscription.updated",
    "subscription.cancelled",
    "subscription.ended",
    "invoice.created",
    "invoice.finalized",
    "invoice.paid",
    "invoice.voided",
    "invoice.closed",
    "invoice.marked_uncollectible",
    "invoice.consolidated",
    "invoice.deleted",
    "invoice.accounting_pdf_generated",
    "quote.accepted",
    "quote.converted",
    "quote.sent",
    "quote.declined",
    "quote.cancelled",
    "quote.expired",
    "quote.conversion_failed",
    "credit_note.created",
    "credit_note.finalized",
    "credit_note.voided",
    "plan.created",
    "plan.published",
    "plan.archived",
    "product.created",
    "product.updated",
    "product.archived",
    "metric.updated",
    "metric.archived",
    "coupon.created",
    "coupon.updated",
    "coupon.archived",
    "addon.created",
    "addon.updated",
    "addon.archived",
    "refund.issued",
    "refund.settled",
    "refund.failed",
    "payment.reversed",
    "payment.reinstated",
    "payment.failed",
    "payment.succeeded",
    "wallet.funded",
    "wallet.debited",
    "wallet.balance_low",
    "wallet.credit_unrecovered",
    "wallet.credit_recovered",
    "wallet.auto_top_up_failed",
    "wallet.auto_top_up_suspended",
    "wallet.auto_top_up_consent_changed",
    "wallet.depleted",
    "wallet.recovered",
    "wallet.auto_top_up_cap_reached",
    "credit_grant.expired",
    "credit_grant.updated",
    "entitlement.usage_threshold_reached",
    "entitlement.limit_reached",
    "spend_limit.threshold_reached",
    "spend_limit.reached",
    "spend_limit.cleared",
    "checkout_session.payment_kept_as_credit",
    "retention.session_completed",
    "retention.contact_requested",
    "feature_request.created",
    "feature_request.resolved",
    "alert.triggered",
    "subscription.renewal_upcoming",
    "invoice.finalize_failed",
    "entitlement.override_ending_soon",
    "entitlement.override_ended",
    "subscription.trial_ending_soon",
    "customer_signal.raised",
    "customer_signal.escalated",
    "customer_signal.resolved",
    "subscription.trial_ended",
    "offer.applied",
    "offer.grant_ended",
    "subscription.price_change.scheduled",
    "subscription.price_change.applied",
    "subscription.price_change.withdrawn",
]
"""The values of :class:`EventType`, which arguments take as plain strings too."""
