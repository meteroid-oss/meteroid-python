# this file is @generated
"""Ai API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    LitellmIngestResult,
    OtlpTraces,
    OtlpTracesResponse,
)
from ..serialization import UNSET, Unset, to_json_value
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
    header_value,
)


class AsyncAi(ApiBaseAsync):
    """Ai API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncAiWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncAiWithRawResponse(self)

    async def ingest_litellm_logs(
        self,
        body: list[dict[str, t.Any]],
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> LitellmIngestResult:
        """Ingest LiteLLM logs

        Plan feature.

        For LiteLLM's generic API logger (`callbacks: ["generic_api"]`): a JSON array
        (`json_array`), one payload (`single`) or NDJSON. Each successful call becomes one
        `llm_tokens` event per token class, `event_id` `<litellm_call_id>:<class>`, so a resent batch
        bills once. `Meteroid-Customer-From` names where the customer's external id is (default
        `customer_org_alias,end_user,team_alias`; also `customer_member_id`, `team_id`, `user_id`,
        `key_alias`); `Meteroid-Event-Code` sets the event code. Payloads with no known customer are
        in `rejected`.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/events/litellm",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(body, list[dict[str, t.Any]]),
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
        return decode_response(response, LitellmIngestResult)

    async def export_traces(
        self,
        body: OtlpTraces,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> OtlpTracesResponse:
        """Export OTLP traces

        Plan feature.

        Bills the LLM calls in an AI gateway's OTLP/HTTP trace export (endpoint
        `/api/v2/events/otlp`): protobuf or JSON, gzipped or not, answered in kind. Each span with
        `gen_ai.usage.*` token attributes becomes one `llm_tokens` event per token class, `event_id`
        `<request id>:<class>`, so a resent batch bills once. Other spans are ignored.

        - `Meteroid-Customer-From`: attributes holding the customer's external id (default
          `meteroid.customer`, then LiteLLM's organization alias, end user and team alias).
        - `Meteroid-Request-Id-From`: default `litellm.call_id`, `gen_ai.request.id`, else
          `<trace id>-`.
        - `Meteroid-Event-Code`: another event code.
        - `Meteroid-Input-Excludes-Cache`: providers (`gen_ai.provider.name`, `*` for all) whose
          input tokens exclude the cache.

        Spans with no known customer are counted in `partialSuccess.rejectedSpans`.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/events/otlp/v1/traces",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(body, OtlpTraces),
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
        return decode_response(response, OtlpTracesResponse)


class AsyncAiWithRawResponse:
    """The methods of :class:`AsyncAi`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncAi) -> None:
        self.ingest_litellm_logs = async_to_raw_response_wrapper(
            resource.ingest_litellm_logs
        )
        self.export_traces = async_to_raw_response_wrapper(resource.export_traces)


class Ai(ApiBaseSync):
    """Ai API."""

    @property
    def with_raw_response(self) -> AiWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AiWithRawResponse(self)

    def ingest_litellm_logs(
        self,
        body: list[dict[str, t.Any]],
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> LitellmIngestResult:
        """Ingest LiteLLM logs

        Plan feature.

        For LiteLLM's generic API logger (`callbacks: ["generic_api"]`): a JSON array
        (`json_array`), one payload (`single`) or NDJSON. Each successful call becomes one
        `llm_tokens` event per token class, `event_id` `<litellm_call_id>:<class>`, so a resent batch
        bills once. `Meteroid-Customer-From` names where the customer's external id is (default
        `customer_org_alias,end_user,team_alias`; also `customer_member_id`, `team_id`, `user_id`,
        `key_alias`); `Meteroid-Event-Code` sets the event code. Payloads with no known customer are
        in `rejected`.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/events/litellm",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(body, list[dict[str, t.Any]]),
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
        return decode_response(response, LitellmIngestResult)

    def export_traces(
        self,
        body: OtlpTraces,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> OtlpTracesResponse:
        """Export OTLP traces

        Plan feature.

        Bills the LLM calls in an AI gateway's OTLP/HTTP trace export (endpoint
        `/api/v2/events/otlp`): protobuf or JSON, gzipped or not, answered in kind. Each span with
        `gen_ai.usage.*` token attributes becomes one `llm_tokens` event per token class, `event_id`
        `<request id>:<class>`, so a resent batch bills once. Other spans are ignored.

        - `Meteroid-Customer-From`: attributes holding the customer's external id (default
          `meteroid.customer`, then LiteLLM's organization alias, end user and team alias).
        - `Meteroid-Request-Id-From`: default `litellm.call_id`, `gen_ai.request.id`, else
          `<trace id>-`.
        - `Meteroid-Event-Code`: another event code.
        - `Meteroid-Input-Excludes-Cache`: providers (`gen_ai.provider.name`, `*` for all) whose
          input tokens exclude the cache.

        Spans with no known customer are counted in `partialSuccess.rejectedSpans`.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/events/otlp/v1/traces",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(body, OtlpTraces),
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
        return decode_response(response, OtlpTracesResponse)


class AiWithRawResponse:
    """The methods of :class:`Ai`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Ai) -> None:
        self.ingest_litellm_logs = to_raw_response_wrapper(resource.ingest_litellm_logs)
        self.export_traces = to_raw_response_wrapper(resource.export_traces)
