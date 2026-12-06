# this file is @generated
"""Features API."""

from __future__ import annotations

import builtins
import typing as t

from .. import models as _models
from ..models import (
    CreateFeature,
    EntitlementInput,
    Feature,
    FeatureList,
    FeatureStatus,
    FeatureType,
    LimitCountedBy,
    LimitCountedByLiteral,
    Order,
    OrderLiteral,
    UpdateFeature,
    UpdateFeatureType,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncFeaturesListPage,
    FeaturesListPage,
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

if t.TYPE_CHECKING:
    from ..models import (
        EntitlementInputParam,
        FeatureTypeParam,
        UpdateFeatureTypeParam,
    )


class AsyncFeatures(ApiBaseAsync):
    """Features API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncFeaturesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncFeaturesWithRawResponse(self)

    def list(
        self,
        *,
        product: str | None = None,
        status: builtins.list[FeatureStatus] | None = None,
        include_archived: bool | None = None,
        applies_per: str | None = None,
        counted_by: LimitCountedBy | LimitCountedByLiteral | str | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Feature, AsyncFeaturesListPage]:
        """List features

        The tenant's features, newest first unless `order=asc`, paged by cursor: the active and
        disabled ones, or
        those of `status` (`archived` to list the archived ones).

        :param product: Only the features of this product, by code or id.
        :param status: Only the features of these statuses (repeatable); archived ones are left out unless asked.
        :param include_archived: The archived features too; refused with `status`, which lists `archived` itself.
        :param applies_per: Only the features applying per this resource type (by code or id), or `customer`.
        :param counted_by: Only the limits counted this way: `events`, `app` or `credits`.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> FeatureList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/features",
                    query_params=serialize_query_params(
                        {
                            "product": product,
                            "status": status,
                            "include_archived": include_archived,
                            "applies_per": applies_per,
                            "counted_by": counted_by,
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
            return decode_response(response, FeatureList)

        paging = CursorPaging[FeatureList, Feature](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncFeaturesListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        code: str,
        name: str,
        type: FeatureType | FeatureTypeParam,
        applies_per: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        defaults: t.Sequence[EntitlementInput | EntitlementInputParam] | None = None,
        description: str | None | Unset = UNSET,
        group: str | None | Unset = UNSET,
        product: str | None | Unset = UNSET,
        unit: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Create a feature

        The feature, the managed quantity its limit counts per unit of and its default rows, in one
        transaction.

        :param applies_per: A resource type, by code or id, for a value per resource (per site); none: the customer as a whole.
        :param code: Lowercase letters, digits, `-` and `_`, starting with a letter or a digit; at most 128.
        :param custom_properties: Values of the tenant's feature properties, by key, checked against their definitions (`GET /custom-property-definitions`).
        :param defaults: The default rows, each naming this feature (its code), before any plan applies: where its product is held, or for every customer with `reach: everyone`.
        :param group: Features of one product sharing a group are listed together, as one row; at most 64 characters.
        :param product: The product it belongs to, by code or id; none: every product's.
        :param unit: A number's or a limit's.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/features",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateFeature(
                        applies_per=applies_per,
                        code=code,
                        custom_properties=custom_properties,
                        defaults=defaults,
                        description=description,
                        group=group,
                        name=name,
                        product=product,
                        type=type,
                        unit=unit,
                    ),
                    CreateFeature,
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
        return decode_response(response, Feature)

    async def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Get a feature

        By id, or by code: the live feature holding it, else the archived one that had it."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/features/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Feature)

    async def update(
        self,
        id_or_code: str,
        *,
        applies_per: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        defaults: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None
        | Unset = UNSET,
        description: str | None | Unset = UNSET,
        group: str | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        product: str | None | Unset = UNSET,
        type: UpdateFeatureType | UpdateFeatureTypeParam | None | Unset = UNSET,
        unit: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Update a feature

        A JSON merge patch of the feature as written, its fields, its quantity and its defaults in
        one transaction. Its type, value type, counting and metric are fixed (`422 invalid` when sent
        otherwise); an option a row still holds cannot be removed; `applies_per` changes only while
        the feature has no rows.

        :param applies_per: `null`: the customer. Refused while the feature has rows, or counts reported by your app.
        :param custom_properties: Merged by key: `null` removes a property.
        :param defaults: Replaces the default rows; `[]` removes them.
        :param group: `null` removes it.
        :param product: `null`: every product's."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/features/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateFeature(
                        applies_per=applies_per,
                        custom_properties=custom_properties,
                        defaults=defaults,
                        description=description,
                        group=group,
                        name=name,
                        product=product,
                        type=type,
                        unit=unit,
                    ),
                    UpdateFeature,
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
        return decode_response(response, Feature)

    async def archive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Archive a feature

        It entitles no one, its code is free for a new feature, and it and its rows are hidden until
        it is unarchived. Archiving an archived feature changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/features/{id_or_code}/archive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Feature)

    async def disable(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Disable a feature

        It entitles no one; its rows and code stay. Disabling a disabled feature changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/features/{id_or_code}/disable",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Feature)

    async def enable(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Enable a feature

        A disabled feature entitles again. Enabling an active feature changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/features/{id_or_code}/enable",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Feature)

    async def unarchive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Unarchive a feature

        Active again with its rows. By id, or by the code it had; `409 code_taken` while a live
        feature holds that code. Unarchiving a feature not archived changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/features/{id_or_code}/unarchive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Feature)


class AsyncFeaturesWithRawResponse:
    """The methods of :class:`AsyncFeatures`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncFeatures) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.disable = async_to_raw_response_wrapper(resource.disable)
        self.enable = async_to_raw_response_wrapper(resource.enable)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class Features(ApiBaseSync):
    """Features API."""

    @property
    def with_raw_response(self) -> FeaturesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return FeaturesWithRawResponse(self)

    def list(
        self,
        *,
        product: str | None = None,
        status: builtins.list[FeatureStatus] | None = None,
        include_archived: bool | None = None,
        applies_per: str | None = None,
        counted_by: LimitCountedBy | LimitCountedByLiteral | str | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> FeaturesListPage:
        """List features

        The tenant's features, newest first unless `order=asc`, paged by cursor: the active and
        disabled ones, or
        those of `status` (`archived` to list the archived ones).

        :param product: Only the features of this product, by code or id.
        :param status: Only the features of these statuses (repeatable); archived ones are left out unless asked.
        :param include_archived: The archived features too; refused with `status`, which lists `archived` itself.
        :param applies_per: Only the features applying per this resource type (by code or id), or `customer`.
        :param counted_by: Only the limits counted this way: `events`, `app` or `credits`.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> FeatureList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/features",
                    query_params=serialize_query_params(
                        {
                            "product": product,
                            "status": status,
                            "include_archived": include_archived,
                            "applies_per": applies_per,
                            "counted_by": counted_by,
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
            return decode_response(response, FeatureList)

        paging = CursorPaging[FeatureList, Feature](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return FeaturesListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        code: str,
        name: str,
        type: FeatureType | FeatureTypeParam,
        applies_per: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        defaults: t.Sequence[EntitlementInput | EntitlementInputParam] | None = None,
        description: str | None | Unset = UNSET,
        group: str | None | Unset = UNSET,
        product: str | None | Unset = UNSET,
        unit: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Create a feature

        The feature, the managed quantity its limit counts per unit of and its default rows, in one
        transaction.

        :param applies_per: A resource type, by code or id, for a value per resource (per site); none: the customer as a whole.
        :param code: Lowercase letters, digits, `-` and `_`, starting with a letter or a digit; at most 128.
        :param custom_properties: Values of the tenant's feature properties, by key, checked against their definitions (`GET /custom-property-definitions`).
        :param defaults: The default rows, each naming this feature (its code), before any plan applies: where its product is held, or for every customer with `reach: everyone`.
        :param group: Features of one product sharing a group are listed together, as one row; at most 64 characters.
        :param product: The product it belongs to, by code or id; none: every product's.
        :param unit: A number's or a limit's.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/features",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateFeature(
                        applies_per=applies_per,
                        code=code,
                        custom_properties=custom_properties,
                        defaults=defaults,
                        description=description,
                        group=group,
                        name=name,
                        product=product,
                        type=type,
                        unit=unit,
                    ),
                    CreateFeature,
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
        return decode_response(response, Feature)

    def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Get a feature

        By id, or by code: the live feature holding it, else the archived one that had it."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/features/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Feature)

    def update(
        self,
        id_or_code: str,
        *,
        applies_per: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        defaults: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None
        | Unset = UNSET,
        description: str | None | Unset = UNSET,
        group: str | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        product: str | None | Unset = UNSET,
        type: UpdateFeatureType | UpdateFeatureTypeParam | None | Unset = UNSET,
        unit: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Update a feature

        A JSON merge patch of the feature as written, its fields, its quantity and its defaults in
        one transaction. Its type, value type, counting and metric are fixed (`422 invalid` when sent
        otherwise); an option a row still holds cannot be removed; `applies_per` changes only while
        the feature has no rows.

        :param applies_per: `null`: the customer. Refused while the feature has rows, or counts reported by your app.
        :param custom_properties: Merged by key: `null` removes a property.
        :param defaults: Replaces the default rows; `[]` removes them.
        :param group: `null` removes it.
        :param product: `null`: every product's."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/features/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateFeature(
                        applies_per=applies_per,
                        custom_properties=custom_properties,
                        defaults=defaults,
                        description=description,
                        group=group,
                        name=name,
                        product=product,
                        type=type,
                        unit=unit,
                    ),
                    UpdateFeature,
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
        return decode_response(response, Feature)

    def archive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Archive a feature

        It entitles no one, its code is free for a new feature, and it and its rows are hidden until
        it is unarchived. Archiving an archived feature changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/features/{id_or_code}/archive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Feature)

    def disable(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Disable a feature

        It entitles no one; its rows and code stay. Disabling a disabled feature changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/features/{id_or_code}/disable",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Feature)

    def enable(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Enable a feature

        A disabled feature entitles again. Enabling an active feature changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/features/{id_or_code}/enable",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Feature)

    def unarchive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Feature:
        """Unarchive a feature

        Active again with its rows. By id, or by the code it had; `409 code_taken` while a live
        feature holds that code. Unarchiving a feature not archived changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/features/{id_or_code}/unarchive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Feature)


class FeaturesWithRawResponse:
    """The methods of :class:`Features`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Features) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.disable = to_raw_response_wrapper(resource.disable)
        self.enable = to_raw_response_wrapper(resource.enable)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
