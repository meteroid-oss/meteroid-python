# this file is @generated
import typing as t

from ..serialization import StrEnum


class ProblemCode(StrEnum):
    """What went wrong. New codes may be added without a new `Meteroid-Version`: read a code you do
    not know by its HTTP status.

    - `invalid_request`: 400. The request could not be read: malformed JSON, a wrong type, an unknown parameter value.
    - `validation_failed`: 422. The request was read but a field or parameter is refused: see `errors`.
    - `not_expressible`: 422. The model cannot express what was asked (a flat price on seats, arrears seats…); `errors` names the field.
    - `not_found`: 404. The resource, or one the request names, does not exist.
    - `code_taken`: 409. The `code` or `external_id` is used by another resource of the same kind.
    - `already_exists`: 409. The resource already exists.
    - `conflict`: 409. The resource's state refuses the change: read `detail`.
    - `invoice_not_draft`: 409. Only a draft takes this; the invoice is issued, paid, void or written off. Correct an issued invoice with a credit note.
    - `invoice_not_finalized`: 409. Only an issued invoice takes this: finalize the draft first.
    - `customer_has_live_subscriptions`: 409. The customer has an active, trialing or pending subscription: cancel it before archiving the customer.
    - `subscription_ended`: 409. The subscription is cancelled, completed or aborted: it takes no more changes.
    - `subscription_change_pending`: 409. A change is already scheduled, or a plan change awaits payment: revoke it, or let its checkout complete or expire.
    - `plan_not_published`: 409. The plan has no published version, or the version asked is its draft: publish it (`POST /api/v2/plans/{id_or_code}/draft/publish`).
    - `no_draft`: 409. The plan has no draft.
    - `resource_required`: 422. The feature applies per resource and the request names none.
    - `stale_set`: 409. The count `set` is older than the operations kept: later adds are unknown.
    - `key_taken`: 409. A resource type's key is held by another type.
    - `resource_limit_reached`: 409. The customer holds as many stored resources of the type as allowed.
    - `credit_rule_disagreement`: 422. Features counted from one credit unit choose alike what usage past zero in the unit does: the request's choice is not another feature's.
    - `credit_overage_unpriced`: 422. Usage past zero in a credit unit would be invoiced at no money: it has no overage price and the credit unit no value in its currency. Set either, or deny access at zero.
    - `credit_deny_needs_enterprise`: 422. Deny access at zero on a limit counted from credits needs the Enterprise edition.
    - `when_refused`: 422. The change cannot take effect at `when`: an immediate downgrade, a date where only now or the period's end are allowed…
    - `payment_declined`: 402. The provider declined the charge; nothing was charged. `detail` says why, fit to show the customer. The same payment method fails again: ask for another.
    - `idempotency_key_reused`: 422. The `Idempotency-Key` was used with another request: use a new key.
    - `idempotency_request_in_progress`: 409. The first request with this `Idempotency-Key` is still running: retry shortly.
    - `idempotency_response_lost`: 409. The first request with this `Idempotency-Key` was applied but its response was lost. Read the resource for its result.
    - `idempotency_response_not_kept`: 409. The first request with this `Idempotency-Key` was applied, but its response was not kept: it held a secret, or was larger than 512 KB. Read the resource by the problem's `id` (a secret has a read of its own); it never runs again.
    - `idempotency_key_required`: 400. The operation moves money and requires an `Idempotency-Key`.
    - `unsupported_version`: 400. `Meteroid-Version` is not a date from the first version to the latest.
    - `unauthorized`: 401. The API key is missing, unknown or revoked.
    - `token_expired`: 401. The client API's customer token is genuine but expired: mint another.
    - `forbidden`: 403. The credentials may not do this: a scope, delegated access, an express organization.
    - `feature_not_available`: 403. The feature is not in the organization's plan or edition, or is turned off.
    - `rate_limited`: 429. Too many requests: retry after `Retry-After`.
    - `payload_too_large`: 413. The request body is too large.
    - `method_not_allowed`: 405. The path does not take this method.
    - `unsupported_media_type`: 415. The body's `Content-Type` is not one the operation takes.
    - `unavailable`: 503. A service the request needs is unavailable: retry later.
    - `not_implemented`: 501. Not implemented in this deployment.
    - `internal_error`: 500. Something failed on Meteroid's side: quote the `request_id` to support.
    - `written_not_read_back`: 500. The write was made, but reading its result back failed: read the resource by the problem's `id` (when the write named one); a retry with the same `Idempotency-Key` answers this again and never writes twice."""

    INVALID_REQUEST = "invalid_request"
    """400. The request could not be read: malformed JSON, a wrong type, an unknown parameter value."""
    VALIDATION_FAILED = "validation_failed"
    """422. The request was read but a field or parameter is refused: see `errors`."""
    NOT_EXPRESSIBLE = "not_expressible"
    """422. The model cannot express what was asked (a flat price on seats, arrears seats…); `errors` names the field."""
    NOT_FOUND = "not_found"
    """404. The resource, or one the request names, does not exist."""
    CODE_TAKEN = "code_taken"
    """409. The `code` or `external_id` is used by another resource of the same kind."""
    ALREADY_EXISTS = "already_exists"
    """409. The resource already exists."""
    CONFLICT = "conflict"
    """409. The resource's state refuses the change: read `detail`."""
    INVOICE_NOT_DRAFT = "invoice_not_draft"
    """409. Only a draft takes this; the invoice is issued, paid, void or written off. Correct an issued invoice with a credit note."""
    INVOICE_NOT_FINALIZED = "invoice_not_finalized"
    """409. Only an issued invoice takes this: finalize the draft first."""
    CUSTOMER_HAS_LIVE_SUBSCRIPTIONS = "customer_has_live_subscriptions"
    """409. The customer has an active, trialing or pending subscription: cancel it before archiving the customer."""
    SUBSCRIPTION_ENDED = "subscription_ended"
    """409. The subscription is cancelled, completed or aborted: it takes no more changes."""
    SUBSCRIPTION_CHANGE_PENDING = "subscription_change_pending"
    """409. A change is already scheduled, or a plan change awaits payment: revoke it, or let its checkout complete or expire."""
    PLAN_NOT_PUBLISHED = "plan_not_published"
    """409. The plan has no published version, or the version asked is its draft: publish it (`POST /api/v2/plans/{id_or_code}/draft/publish`)."""
    NO_DRAFT = "no_draft"
    """409. The plan has no draft."""
    RESOURCE_REQUIRED = "resource_required"
    """422. The feature applies per resource and the request names none."""
    STALE_SET = "stale_set"
    """409. The count `set` is older than the operations kept: later adds are unknown."""
    KEY_TAKEN = "key_taken"
    """409. A resource type's key is held by another type."""
    RESOURCE_LIMIT_REACHED = "resource_limit_reached"
    """409. The customer holds as many stored resources of the type as allowed."""
    CREDIT_RULE_DISAGREEMENT = "credit_rule_disagreement"
    """422. Features counted from one credit unit choose alike what usage past zero in the unit does: the request's choice is not another feature's."""
    CREDIT_OVERAGE_UNPRICED = "credit_overage_unpriced"
    """422. Usage past zero in a credit unit would be invoiced at no money: it has no overage price and the credit unit no value in its currency. Set either, or deny access at zero."""
    CREDIT_DENY_NEEDS_ENTERPRISE = "credit_deny_needs_enterprise"
    """422. Deny access at zero on a limit counted from credits needs the Enterprise edition."""
    WHEN_REFUSED = "when_refused"
    """422. The change cannot take effect at `when`: an immediate downgrade, a date where only now or the period's end are allowed…"""
    PAYMENT_DECLINED = "payment_declined"
    """402. The provider declined the charge; nothing was charged. `detail` says why, fit to show the customer. The same payment method fails again: ask for another."""
    IDEMPOTENCY_KEY_REUSED = "idempotency_key_reused"
    """422. The `Idempotency-Key` was used with another request: use a new key."""
    IDEMPOTENCY_REQUEST_IN_PROGRESS = "idempotency_request_in_progress"
    """409. The first request with this `Idempotency-Key` is still running: retry shortly."""
    IDEMPOTENCY_RESPONSE_LOST = "idempotency_response_lost"
    """409. The first request with this `Idempotency-Key` was applied but its response was lost. Read the resource for its result."""
    IDEMPOTENCY_RESPONSE_NOT_KEPT = "idempotency_response_not_kept"
    """409. The first request with this `Idempotency-Key` was applied, but its response was not kept: it held a secret, or was larger than 512 KB. Read the resource by the problem's `id` (a secret has a read of its own); it never runs again."""
    IDEMPOTENCY_KEY_REQUIRED = "idempotency_key_required"
    """400. The operation moves money and requires an `Idempotency-Key`."""
    UNSUPPORTED_VERSION = "unsupported_version"
    """400. `Meteroid-Version` is not a date from the first version to the latest."""
    UNAUTHORIZED = "unauthorized"
    """401. The API key is missing, unknown or revoked."""
    TOKEN_EXPIRED = "token_expired"
    """401. The client API's customer token is genuine but expired: mint another."""
    FORBIDDEN = "forbidden"
    """403. The credentials may not do this: a scope, delegated access, an express organization."""
    FEATURE_NOT_AVAILABLE = "feature_not_available"
    """403. The feature is not in the organization's plan or edition, or is turned off."""
    RATE_LIMITED = "rate_limited"
    """429. Too many requests: retry after `Retry-After`."""
    PAYLOAD_TOO_LARGE = "payload_too_large"
    """413. The request body is too large."""
    METHOD_NOT_ALLOWED = "method_not_allowed"
    """405. The path does not take this method."""
    UNSUPPORTED_MEDIA_TYPE = "unsupported_media_type"
    """415. The body's `Content-Type` is not one the operation takes."""
    UNAVAILABLE = "unavailable"
    """503. A service the request needs is unavailable: retry later."""
    NOT_IMPLEMENTED = "not_implemented"
    """501. Not implemented in this deployment."""
    INTERNAL_ERROR = "internal_error"
    """500. Something failed on Meteroid's side: quote the `request_id` to support."""
    WRITTEN_NOT_READ_BACK = "written_not_read_back"
    """500. The write was made, but reading its result back failed: read the resource by the problem's `id` (when the write named one); a retry with the same `Idempotency-Key` answers this again and never writes twice."""


ProblemCodeLiteral: t.TypeAlias = t.Literal[
    "invalid_request",
    "validation_failed",
    "not_expressible",
    "not_found",
    "code_taken",
    "already_exists",
    "conflict",
    "invoice_not_draft",
    "invoice_not_finalized",
    "customer_has_live_subscriptions",
    "subscription_ended",
    "subscription_change_pending",
    "plan_not_published",
    "no_draft",
    "resource_required",
    "stale_set",
    "key_taken",
    "resource_limit_reached",
    "credit_rule_disagreement",
    "credit_overage_unpriced",
    "credit_deny_needs_enterprise",
    "when_refused",
    "payment_declined",
    "idempotency_key_reused",
    "idempotency_request_in_progress",
    "idempotency_response_lost",
    "idempotency_response_not_kept",
    "idempotency_key_required",
    "unsupported_version",
    "unauthorized",
    "token_expired",
    "forbidden",
    "feature_not_available",
    "rate_limited",
    "payload_too_large",
    "method_not_allowed",
    "unsupported_media_type",
    "unavailable",
    "not_implemented",
    "internal_error",
    "written_not_read_back",
]
"""The values of :class:`ProblemCode`, which arguments take as plain strings too."""
