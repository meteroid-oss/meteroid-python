# this file is @generated
"""Resource types API."""

from __future__ import annotations

import builtins
import typing as t

from .. import models as _models
from ..models import (
    CreateResourceType,
    ResourceType,
    ResourceTypeList,
    UpdateResourceType,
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
    serialize_query_params,
)

if t.TYPE_CHECKING:
    pass


class AsyncResourceTypes(ApiBaseAsync):
    """Resource types API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncResourceTypesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncResourceTypesWithRawResponse(self)

    async def list(
        self,
        *,
        include_archived: bool | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ResourceTypeList:
        """List resource types

        The tenant's resource types, by code; archived ones only with `include_archived`. A tenant
        has few, so the list is not paged.

        :param include_archived: Archived types too."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/resource-types",
                query_params=serialize_query_params(
                    {
                        "include_archived": include_archived,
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
        return decode_response(response, ResourceTypeList)

    async def create(
        self,
        *,
        code: str,
        keys: builtins.list[str],
        name: str,
        plural_name: str,
        attributes: dict[str, builtins.list[str]] | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ResourceType:
        """Create a resource type

        A type of what customers have several of, with the keys identifying one (unique across the
        tenant's types: one another type holds is `409 key_taken`) and its attributes' closed lists
        of values. Its code is immutable.

        :param attributes: Each attribute with its closed list of values; none when left out.
        :param code: Lowercase letters, digits and underscores (`site`); immutable.
        :param keys: At least one, the canonical first (`["site_id", "website_id"]`). A key another type holds is `409 code_taken` at `/keys`.
        :param name: What one is called (`Site`), 1 to 255 characters.
        :param plural_name: What several are called (`Sites`).
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/resource-types",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateResourceType(
                        attributes=attributes,
                        code=code,
                        keys=keys,
                        name=name,
                        plural_name=plural_name,
                    ),
                    CreateResourceType,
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
        return decode_response(response, ResourceType)

    async def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ResourceType:
        """Get a resource type

        A resource type, by id or code, archived or not."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/resource-types/{id_or_code}",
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
        return decode_response(response, ResourceType)

    async def update(
        self,
        id_or_code: str,
        *,
        attributes: dict[str, builtins.list[str]] | None | Unset = UNSET,
        keys: builtins.list[str] | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        plural_name: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ResourceType:
        """Update a resource type

        A merge patch: its names, keys and attributes, each list replaced whole. Keys are checked as
        on create; removing an attribute value a resource or a row's condition uses is refused, the
        uses listed.

        :param attributes: Removing a value a resource or a row's condition uses is refused, the uses listed.
        :param keys: The same clash check as on create; refused while a subscription for one of the type's resources prices a metric."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/resource-types/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateResourceType(
                        attributes=attributes,
                        keys=keys,
                        name=name,
                        plural_name=plural_name,
                    ),
                    UpdateResourceType,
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
        return decode_response(response, ResourceType)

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
    ) -> ResourceType:
        """Archive a resource type

        It still resolves in checks, its resources and rows keep working; it takes no new resource
        nor row.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/resource-types/{id_or_code}/archive",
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
        return decode_response(response, ResourceType)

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
    ) -> ResourceType:
        """Unarchive a resource type

        It takes new resources and rows again.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/resource-types/{id_or_code}/unarchive",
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
        return decode_response(response, ResourceType)


class AsyncResourceTypesWithRawResponse:
    """The methods of :class:`AsyncResourceTypes`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncResourceTypes) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class ResourceTypes(ApiBaseSync):
    """Resource types API."""

    @property
    def with_raw_response(self) -> ResourceTypesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return ResourceTypesWithRawResponse(self)

    def list(
        self,
        *,
        include_archived: bool | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ResourceTypeList:
        """List resource types

        The tenant's resource types, by code; archived ones only with `include_archived`. A tenant
        has few, so the list is not paged.

        :param include_archived: Archived types too."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/resource-types",
                query_params=serialize_query_params(
                    {
                        "include_archived": include_archived,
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
        return decode_response(response, ResourceTypeList)

    def create(
        self,
        *,
        code: str,
        keys: builtins.list[str],
        name: str,
        plural_name: str,
        attributes: dict[str, builtins.list[str]] | None = None,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ResourceType:
        """Create a resource type

        A type of what customers have several of, with the keys identifying one (unique across the
        tenant's types: one another type holds is `409 key_taken`) and its attributes' closed lists
        of values. Its code is immutable.

        :param attributes: Each attribute with its closed list of values; none when left out.
        :param code: Lowercase letters, digits and underscores (`site`); immutable.
        :param keys: At least one, the canonical first (`["site_id", "website_id"]`). A key another type holds is `409 code_taken` at `/keys`.
        :param name: What one is called (`Site`), 1 to 255 characters.
        :param plural_name: What several are called (`Sites`).
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/resource-types",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateResourceType(
                        attributes=attributes,
                        code=code,
                        keys=keys,
                        name=name,
                        plural_name=plural_name,
                    ),
                    CreateResourceType,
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
        return decode_response(response, ResourceType)

    def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ResourceType:
        """Get a resource type

        A resource type, by id or code, archived or not."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/resource-types/{id_or_code}",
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
        return decode_response(response, ResourceType)

    def update(
        self,
        id_or_code: str,
        *,
        attributes: dict[str, builtins.list[str]] | None | Unset = UNSET,
        keys: builtins.list[str] | None | Unset = UNSET,
        name: str | None | Unset = UNSET,
        plural_name: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ResourceType:
        """Update a resource type

        A merge patch: its names, keys and attributes, each list replaced whole. Keys are checked as
        on create; removing an attribute value a resource or a row's condition uses is refused, the
        uses listed.

        :param attributes: Removing a value a resource or a row's condition uses is refused, the uses listed.
        :param keys: The same clash check as on create; refused while a subscription for one of the type's resources prices a metric."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/resource-types/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateResourceType(
                        attributes=attributes,
                        keys=keys,
                        name=name,
                        plural_name=plural_name,
                    ),
                    UpdateResourceType,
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
        return decode_response(response, ResourceType)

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
    ) -> ResourceType:
        """Archive a resource type

        It still resolves in checks, its resources and rows keep working; it takes no new resource
        nor row.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/resource-types/{id_or_code}/archive",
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
        return decode_response(response, ResourceType)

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
    ) -> ResourceType:
        """Unarchive a resource type

        It takes new resources and rows again.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/resource-types/{id_or_code}/unarchive",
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
        return decode_response(response, ResourceType)


class ResourceTypesWithRawResponse:
    """The methods of :class:`ResourceTypes`, returning an :class:`APIResponse`."""

    def __init__(self, resource: ResourceTypes) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
