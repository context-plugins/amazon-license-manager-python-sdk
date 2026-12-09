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
from ..errors.create_license_error import CreateLicenseErrorBody, create_license_error_mapper
from ..errors.delete_license_error import DeleteLicenseErrorBody, delete_license_error_mapper
from ..errors.get_license_error import GetLicenseErrorBody, get_license_error_mapper
from ..errors.list_licenses_error import ListLicensesErrorBody, list_licenses_error_mapper
from ..models.enums.x_amz_target_aws_license_manager_license_api import XAmzTargetAwsLicenseManagerLicenseApiOrStr
from ..models.enums.x_amz_target_delete_license import XAmzTargetDeleteLicenseOrStr
from ..models.enums.x_amz_target_get_license import XAmzTargetGetLicenseOrStr
from ..models.enums.x_amz_target_list_licenses import XAmzTargetListLicensesOrStr
from ..server.server import Server


class LicenseApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LicenseApiWithRawResponse(client, server, auth)

    def create_license(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_license(x_amz_target, request_options=request_options))

    def delete_license(
        self, x_amz_target: XAmzTargetDeleteLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException ConflictException InvalidParameterValueException;
                ValidationException RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_license(x_amz_target, request_options=request_options))

    def get_license(
        self, x_amz_target: XAmzTargetGetLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets detailed information about the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_license(x_amz_target, request_options=request_options))

    def list_licenses(
        self, x_amz_target: XAmzTargetListLicensesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the licenses for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_licenses(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LicenseApiWithRawResponse:
        return self._with_raw_response


class AsyncLicenseApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLicenseApiWithRawResponse(client, server, auth)

    async def create_license(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_license(x_amz_target, request_options=request_options))

    async def delete_license(
        self, x_amz_target: XAmzTargetDeleteLicenseOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException ConflictException InvalidParameterValueException;
                ValidationException RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_license(x_amz_target, request_options=request_options))

    async def get_license(
        self, x_amz_target: XAmzTargetGetLicenseOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets detailed information about the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_license(x_amz_target, request_options=request_options))

    async def list_licenses(
        self, x_amz_target: XAmzTargetListLicensesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the licenses for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_licenses(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLicenseApiWithRawResponse:
        return self._with_raw_response


class LicenseApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_license(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLicenseErrorBody]:
        """Creates a license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicense"),
            headers=[
                param[XAmzTargetAwsLicenseManagerLicenseApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_license_error_mapper,
            request_options=request_options,
        )

    def delete_license(
        self, x_amz_target: XAmzTargetDeleteLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLicenseErrorBody]:
        """Deletes the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLicense"),
            headers=[
                param[XAmzTargetDeleteLicenseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_license_error_mapper,
            request_options=request_options,
        )

    def get_license(
        self, x_amz_target: XAmzTargetGetLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLicenseErrorBody]:
        """Gets detailed information about the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicense"),
            headers=[
                param[XAmzTargetGetLicenseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_license_error_mapper,
            request_options=request_options,
        )

    def list_licenses(
        self, x_amz_target: XAmzTargetListLicensesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLicensesErrorBody]:
        """Lists the licenses for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenses"),
            headers=[
                param[XAmzTargetListLicensesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_licenses_error_mapper,
            request_options=request_options,
        )


class AsyncLicenseApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_license(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLicenseErrorBody]:
        """Creates a license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicense"),
            headers=[
                param[XAmzTargetAwsLicenseManagerLicenseApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_license_error_mapper,
            request_options=request_options,
        )

    async def delete_license(
        self, x_amz_target: XAmzTargetDeleteLicenseOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLicenseErrorBody]:
        """Deletes the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLicense"),
            headers=[
                param[XAmzTargetDeleteLicenseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_license_error_mapper,
            request_options=request_options,
        )

    async def get_license(
        self, x_amz_target: XAmzTargetGetLicenseOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLicenseErrorBody]:
        """Gets detailed information about the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicense"),
            headers=[
                param[XAmzTargetGetLicenseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_license_error_mapper,
            request_options=request_options,
        )

    async def list_licenses(
        self, x_amz_target: XAmzTargetListLicensesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLicensesErrorBody]:
        """Lists the licenses for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenses"),
            headers=[
                param[XAmzTargetListLicensesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_licenses_error_mapper,
            request_options=request_options,
        )
