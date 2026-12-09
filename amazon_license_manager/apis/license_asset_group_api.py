from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_license_asset_group_error import (
    CreateLicenseAssetGroupErrorBody,
    create_license_asset_group_error_mapper,
)
from ..errors.delete_license_asset_group_error import (
    DeleteLicenseAssetGroupErrorBody,
    delete_license_asset_group_error_mapper,
)
from ..errors.get_license_asset_group_error import GetLicenseAssetGroupErrorBody, get_license_asset_group_error_mapper
from ..errors.list_license_asset_groups_error import (
    ListLicenseAssetGroupsErrorBody,
    list_license_asset_groups_error_mapper,
)
from ..errors.update_license_asset_group_error import (
    UpdateLicenseAssetGroupErrorBody,
    update_license_asset_group_error_mapper,
)
from ..models.enums.x_amz_target_aws_license_manager_license_asset_group_api import (
    XAmzTargetAwsLicenseManagerLicenseAssetGroupApiOrStr,
)
from ..models.enums.x_amz_target_delete_license_asset_group import XAmzTargetDeleteLicenseAssetGroupOrStr
from ..models.enums.x_amz_target_get_license_asset_group import XAmzTargetGetLicenseAssetGroupOrStr
from ..models.enums.x_amz_target_list_license_asset_groups import XAmzTargetListLicenseAssetGroupsOrStr
from ..models.enums.x_amz_target_update_license_asset_group import XAmzTargetUpdateLicenseAssetGroupOrStr
from ..server.server import Server


class LicenseAssetGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LicenseAssetGroupApiWithRawResponse(client, server, auth)

    def create_license_asset_group(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_license_asset_group(x_amz_target, request_options=request_options))

    def delete_license_asset_group(
        self,
        x_amz_target: XAmzTargetDeleteLicenseAssetGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_license_asset_group(x_amz_target, request_options=request_options))

    def get_license_asset_group(
        self, x_amz_target: XAmzTargetGetLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_license_asset_group(x_amz_target, request_options=request_options))

    def list_license_asset_groups(
        self,
        x_amz_target: XAmzTargetListLicenseAssetGroupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists license asset groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_license_asset_groups(x_amz_target, request_options=request_options))

    def update_license_asset_group(
        self,
        x_amz_target: XAmzTargetUpdateLicenseAssetGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_license_asset_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LicenseAssetGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncLicenseAssetGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLicenseAssetGroupApiWithRawResponse(client, server, auth)

    async def create_license_asset_group(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_license_asset_group(x_amz_target, request_options=request_options)
        )

    async def delete_license_asset_group(
        self,
        x_amz_target: XAmzTargetDeleteLicenseAssetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_license_asset_group(x_amz_target, request_options=request_options)
        )

    async def get_license_asset_group(
        self,
        x_amz_target: XAmzTargetGetLicenseAssetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_license_asset_group(x_amz_target, request_options=request_options)
        )

    async def list_license_asset_groups(
        self,
        x_amz_target: XAmzTargetListLicenseAssetGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists license asset groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_license_asset_groups(x_amz_target, request_options=request_options)
        )

    async def update_license_asset_group(
        self,
        x_amz_target: XAmzTargetUpdateLicenseAssetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_license_asset_group(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLicenseAssetGroupApiWithRawResponse:
        return self._with_raw_response


class LicenseAssetGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_license_asset_group(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLicenseAssetGroupErrorBody]:
        """Creates a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicenseAssetGroup"),
            headers=[
                param[XAmzTargetAwsLicenseManagerLicenseAssetGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_license_asset_group_error_mapper,
            request_options=request_options,
        )

    def delete_license_asset_group(
        self,
        x_amz_target: XAmzTargetDeleteLicenseAssetGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLicenseAssetGroupErrorBody]:
        """Deletes a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLicenseAssetGroup"),
            headers=[
                param[XAmzTargetDeleteLicenseAssetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_license_asset_group_error_mapper,
            request_options=request_options,
        )

    def get_license_asset_group(
        self, x_amz_target: XAmzTargetGetLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLicenseAssetGroupErrorBody]:
        """Gets a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicenseAssetGroup"),
            headers=[
                param[XAmzTargetGetLicenseAssetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_license_asset_group_error_mapper,
            request_options=request_options,
        )

    def list_license_asset_groups(
        self,
        x_amz_target: XAmzTargetListLicenseAssetGroupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseAssetGroupsErrorBody]:
        """Lists license asset groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseAssetGroups"),
            headers=[
                param[XAmzTargetListLicenseAssetGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_license_asset_groups_error_mapper,
            request_options=request_options,
        )

    def update_license_asset_group(
        self,
        x_amz_target: XAmzTargetUpdateLicenseAssetGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLicenseAssetGroupErrorBody]:
        """Updates a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLicenseAssetGroup"),
            headers=[
                param[XAmzTargetUpdateLicenseAssetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_license_asset_group_error_mapper,
            request_options=request_options,
        )


class AsyncLicenseAssetGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_license_asset_group(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLicenseAssetGroupErrorBody]:
        """Creates a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicenseAssetGroup"),
            headers=[
                param[XAmzTargetAwsLicenseManagerLicenseAssetGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_license_asset_group_error_mapper,
            request_options=request_options,
        )

    async def delete_license_asset_group(
        self,
        x_amz_target: XAmzTargetDeleteLicenseAssetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLicenseAssetGroupErrorBody]:
        """Deletes a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLicenseAssetGroup"),
            headers=[
                param[XAmzTargetDeleteLicenseAssetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_license_asset_group_error_mapper,
            request_options=request_options,
        )

    async def get_license_asset_group(
        self,
        x_amz_target: XAmzTargetGetLicenseAssetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLicenseAssetGroupErrorBody]:
        """Gets a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicenseAssetGroup"),
            headers=[
                param[XAmzTargetGetLicenseAssetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_license_asset_group_error_mapper,
            request_options=request_options,
        )

    async def list_license_asset_groups(
        self,
        x_amz_target: XAmzTargetListLicenseAssetGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseAssetGroupsErrorBody]:
        """Lists license asset groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseAssetGroups"),
            headers=[
                param[XAmzTargetListLicenseAssetGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_license_asset_groups_error_mapper,
            request_options=request_options,
        )

    async def update_license_asset_group(
        self,
        x_amz_target: XAmzTargetUpdateLicenseAssetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLicenseAssetGroupErrorBody]:
        """Updates a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLicenseAssetGroup"),
            headers=[
                param[XAmzTargetUpdateLicenseAssetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_license_asset_group_error_mapper,
            request_options=request_options,
        )
