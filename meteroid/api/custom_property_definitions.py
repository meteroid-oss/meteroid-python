# this file is @generated
"""Custom property definitions API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    CreateCustomPropertyDefinition,
    CustomPropertyConfig,
    CustomPropertyDefinition,
    CustomPropertyDefinitionList,
    CustomPropertyEntity,
    CustomPropertyEntityLiteral,
    CustomPropertyType,
    CustomPropertyTypeLiteral,
    Order,
    OrderLiteral,
    UpdateCustomPropertyDefinition,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncCustomPropertyDefinitionsListPage,
    CustomPropertyDefinitionsListPage,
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
        CustomPropertyConfigParam,
    )


class AsyncCustomPropertyDefinitions(ApiBaseAsync):
    """Custom property definitions API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCustomPropertyDefinitionsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCustomPropertyDefinitionsWithRawResponse(self)

    def list(
        self,
        *,
        entity_type: CustomPropertyEntity
        | CustomPropertyEntityLiteral
        | str
        | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[
        CustomPropertyDefinition, AsyncCustomPropertyDefinitionsListPage
    ]:
        """List custom property definitions

        The tenant's definitions newest first unless `order=asc`, paged by cursor; archived ones left
        out unless asked.

        :param entity_type: Only the definitions of this entity type.
        :param include_archived: Archived definitions too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> CustomPropertyDefinitionList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/custom-property-definitions",
                    query_params=serialize_query_params(
                        {
                            "entity_type": entity_type,
                            "include_archived": include_archived,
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
            return decode_response(response, CustomPropertyDefinitionList)

        paging = CursorPaging[CustomPropertyDefinitionList, CustomPropertyDefinition](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncCustomPropertyDefinitionsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        entity_type: CustomPropertyEntity | CustomPropertyEntityLiteral | str,
        key: str,
        name: str,
        type: CustomPropertyType | CustomPropertyTypeLiteral | str,
        config: CustomPropertyConfig | CustomPropertyConfigParam | None = None,
        default_value: t.Any = None,
        description: str | None | Unset = UNSET,
        display_order: int | None = None,
        required: bool | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomPropertyDefinition:
        """Create a custom property definition

        Plan feature.

        Its key is unique among the live definitions of its entity type; the key, the entity type
        and the type never change.

        :param config: What a value is checked against, beside its type; only the fields of the type are read.
        :param default_value: The value a resource created without one gets, of the property's type.
        :param description: What the property is for.
        :param display_order: Where the dashboard shows it, lowest first; 0 by default.
        :param entity_type: The resource it applies to; immutable.
        :param key: Letters, digits and `_`, at most 128; immutable.
        :param name: The property's name, as the dashboard shows it.
        :param required: A resource of its type is refused without a value; `false` by default.
        :param type: What its value is; immutable.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/custom-property-definitions",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateCustomPropertyDefinition(
                        config=config,
                        default_value=default_value,
                        description=description,
                        display_order=display_order,
                        entity_type=entity_type,
                        key=key,
                        name=name,
                        required=required,
                        type=type,
                    ),
                    CreateCustomPropertyDefinition,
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
        return decode_response(response, CustomPropertyDefinition)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomPropertyDefinition:
        """Get a custom property definition

        By id; an archived one too."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/custom-property-definitions/{id}",
                path_params={
                    "id": id,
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
        return decode_response(response, CustomPropertyDefinition)

    async def update(
        self,
        id: str,
        *,
        config: CustomPropertyConfig | CustomPropertyConfigParam | None | Unset = UNSET,
        default_value: t.Any = None,
        description: str | None | Unset = UNSET,
        display_order: int | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        required: bool | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomPropertyDefinition:
        """Update a custom property definition

        Plan feature.

        A merge patch of its name, description, config, `required`, default value and display order.

        :param config: Replaces the config whole.
        :param default_value: The value a resource created without one gets; `null` removes it.
        :param description: What the property is for; `null` removes it.
        :param display_order: Where the dashboard shows it, lowest first.
        :param name: The property's name.
        :param required: A resource of its type is refused without a value."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/custom-property-definitions/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateCustomPropertyDefinition(
                        config=config,
                        default_value=default_value,
                        description=description,
                        display_order=display_order,
                        name=name,
                        required=required,
                    ),
                    UpdateCustomPropertyDefinition,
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
        return decode_response(response, CustomPropertyDefinition)

    async def archive(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomPropertyDefinition:
        """Archive a custom property definition

        Plan feature.

        It is no longer checked on writes and its key is free for a new definition; the values
        resources hold under it are kept. Archiving an archived definition changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/custom-property-definitions/{id}/archive",
                path_params={
                    "id": id,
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
        return decode_response(response, CustomPropertyDefinition)

    async def unarchive(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomPropertyDefinition:
        """Restore an archived custom property definition

        Plan feature.

        Checked on writes again. Refused while another live definition of its entity type holds its
        key. Restoring a live definition changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/custom-property-definitions/{id}/unarchive",
                path_params={
                    "id": id,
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
        return decode_response(response, CustomPropertyDefinition)


class AsyncCustomPropertyDefinitionsWithRawResponse:
    """The methods of :class:`AsyncCustomPropertyDefinitions`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCustomPropertyDefinitions) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class CustomPropertyDefinitions(ApiBaseSync):
    """Custom property definitions API."""

    @property
    def with_raw_response(self) -> CustomPropertyDefinitionsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CustomPropertyDefinitionsWithRawResponse(self)

    def list(
        self,
        *,
        entity_type: CustomPropertyEntity
        | CustomPropertyEntityLiteral
        | str
        | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomPropertyDefinitionsListPage:
        """List custom property definitions

        The tenant's definitions newest first unless `order=asc`, paged by cursor; archived ones left
        out unless asked.

        :param entity_type: Only the definitions of this entity type.
        :param include_archived: Archived definitions too.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> CustomPropertyDefinitionList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/custom-property-definitions",
                    query_params=serialize_query_params(
                        {
                            "entity_type": entity_type,
                            "include_archived": include_archived,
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
            return decode_response(response, CustomPropertyDefinitionList)

        paging = CursorPaging[CustomPropertyDefinitionList, CustomPropertyDefinition](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return CustomPropertyDefinitionsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        entity_type: CustomPropertyEntity | CustomPropertyEntityLiteral | str,
        key: str,
        name: str,
        type: CustomPropertyType | CustomPropertyTypeLiteral | str,
        config: CustomPropertyConfig | CustomPropertyConfigParam | None = None,
        default_value: t.Any = None,
        description: str | None | Unset = UNSET,
        display_order: int | None = None,
        required: bool | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomPropertyDefinition:
        """Create a custom property definition

        Plan feature.

        Its key is unique among the live definitions of its entity type; the key, the entity type
        and the type never change.

        :param config: What a value is checked against, beside its type; only the fields of the type are read.
        :param default_value: The value a resource created without one gets, of the property's type.
        :param description: What the property is for.
        :param display_order: Where the dashboard shows it, lowest first; 0 by default.
        :param entity_type: The resource it applies to; immutable.
        :param key: Letters, digits and `_`, at most 128; immutable.
        :param name: The property's name, as the dashboard shows it.
        :param required: A resource of its type is refused without a value; `false` by default.
        :param type: What its value is; immutable.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/custom-property-definitions",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateCustomPropertyDefinition(
                        config=config,
                        default_value=default_value,
                        description=description,
                        display_order=display_order,
                        entity_type=entity_type,
                        key=key,
                        name=name,
                        required=required,
                        type=type,
                    ),
                    CreateCustomPropertyDefinition,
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
        return decode_response(response, CustomPropertyDefinition)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomPropertyDefinition:
        """Get a custom property definition

        By id; an archived one too."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/custom-property-definitions/{id}",
                path_params={
                    "id": id,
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
        return decode_response(response, CustomPropertyDefinition)

    def update(
        self,
        id: str,
        *,
        config: CustomPropertyConfig | CustomPropertyConfigParam | None | Unset = UNSET,
        default_value: t.Any = None,
        description: str | None | Unset = UNSET,
        display_order: int | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        required: bool | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomPropertyDefinition:
        """Update a custom property definition

        Plan feature.

        A merge patch of its name, description, config, `required`, default value and display order.

        :param config: Replaces the config whole.
        :param default_value: The value a resource created without one gets; `null` removes it.
        :param description: What the property is for; `null` removes it.
        :param display_order: Where the dashboard shows it, lowest first.
        :param name: The property's name.
        :param required: A resource of its type is refused without a value."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/custom-property-definitions/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateCustomPropertyDefinition(
                        config=config,
                        default_value=default_value,
                        description=description,
                        display_order=display_order,
                        name=name,
                        required=required,
                    ),
                    UpdateCustomPropertyDefinition,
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
        return decode_response(response, CustomPropertyDefinition)

    def archive(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomPropertyDefinition:
        """Archive a custom property definition

        Plan feature.

        It is no longer checked on writes and its key is free for a new definition; the values
        resources hold under it are kept. Archiving an archived definition changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/custom-property-definitions/{id}/archive",
                path_params={
                    "id": id,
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
        return decode_response(response, CustomPropertyDefinition)

    def unarchive(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CustomPropertyDefinition:
        """Restore an archived custom property definition

        Plan feature.

        Checked on writes again. Refused while another live definition of its entity type holds its
        key. Restoring a live definition changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/custom-property-definitions/{id}/unarchive",
                path_params={
                    "id": id,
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
        return decode_response(response, CustomPropertyDefinition)


class CustomPropertyDefinitionsWithRawResponse:
    """The methods of :class:`CustomPropertyDefinitions`, returning an :class:`APIResponse`."""

    def __init__(self, resource: CustomPropertyDefinitions) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
