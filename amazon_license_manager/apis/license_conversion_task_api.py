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
from ..errors.create_license_conversion_task_for_resource_error import (
    CreateLicenseConversionTaskForResourceErrorBody,
    create_license_conversion_task_for_resource_error_mapper,
)
from ..errors.get_license_conversion_task_error import (
    GetLicenseConversionTaskErrorBody,
    get_license_conversion_task_error_mapper,
)
from ..errors.list_license_conversion_tasks_error import (
    ListLicenseConversionTasksErrorBody,
    list_license_conversion_tasks_error_mapper,
)
from ..models.enums.x_amz_target_aws_license_manager_license_conversion_task_api import (
    XAmzTargetAwsLicenseManagerLicenseConversionTaskApiOrStr,
)
from ..models.enums.x_amz_target_get_license_conversion_task import XAmzTargetGetLicenseConversionTaskOrStr
from ..models.enums.x_amz_target_list_license_conversion_tasks import XAmzTargetListLicenseConversionTasksOrStr
from ..server.server import Server


class LicenseConversionTaskApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LicenseConversionTaskApiWithRawResponse(client, server, auth)

    def create_license_conversion_task_for_resource(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseConversionTaskApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new license conversion task.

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
            self._with_raw_response.create_license_conversion_task_for_resource(
                x_amz_target, request_options=request_options
            ),
        )

    def get_license_conversion_task(
        self,
        x_amz_target: XAmzTargetGetLicenseConversionTaskOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the specified license type conversion task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_license_conversion_task(x_amz_target, request_options=request_options)
        )

    def list_license_conversion_tasks(
        self,
        x_amz_target: XAmzTargetListLicenseConversionTasksOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the license type conversion tasks for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_license_conversion_tasks(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LicenseConversionTaskApiWithRawResponse:
        return self._with_raw_response


class AsyncLicenseConversionTaskApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLicenseConversionTaskApiWithRawResponse(client, server, auth)

    async def create_license_conversion_task_for_resource(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseConversionTaskApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new license conversion task.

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
            await self._with_raw_response.create_license_conversion_task_for_resource(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_license_conversion_task(
        self,
        x_amz_target: XAmzTargetGetLicenseConversionTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the specified license type conversion task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_license_conversion_task(x_amz_target, request_options=request_options)
        )

    async def list_license_conversion_tasks(
        self,
        x_amz_target: XAmzTargetListLicenseConversionTasksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the license type conversion tasks for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_license_conversion_tasks(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLicenseConversionTaskApiWithRawResponse:
        return self._with_raw_response


class LicenseConversionTaskApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_license_conversion_task_for_resource(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseConversionTaskApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLicenseConversionTaskForResourceErrorBody]:
        """Creates a new license conversion task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicenseConversionTaskForResource"),
            headers=[
                param[XAmzTargetAwsLicenseManagerLicenseConversionTaskApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_license_conversion_task_for_resource_error_mapper,
            request_options=request_options,
        )

    def get_license_conversion_task(
        self,
        x_amz_target: XAmzTargetGetLicenseConversionTaskOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLicenseConversionTaskErrorBody]:
        """Gets information about the specified license type conversion task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicenseConversionTask"),
            headers=[
                param[XAmzTargetGetLicenseConversionTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_license_conversion_task_error_mapper,
            request_options=request_options,
        )

    def list_license_conversion_tasks(
        self,
        x_amz_target: XAmzTargetListLicenseConversionTasksOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseConversionTasksErrorBody]:
        """Lists the license type conversion tasks for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseConversionTasks"),
            headers=[
                param[XAmzTargetListLicenseConversionTasksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_license_conversion_tasks_error_mapper,
            request_options=request_options,
        )


class AsyncLicenseConversionTaskApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_license_conversion_task_for_resource(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseConversionTaskApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLicenseConversionTaskForResourceErrorBody]:
        """Creates a new license conversion task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicenseConversionTaskForResource"),
            headers=[
                param[XAmzTargetAwsLicenseManagerLicenseConversionTaskApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_license_conversion_task_for_resource_error_mapper,
            request_options=request_options,
        )

    async def get_license_conversion_task(
        self,
        x_amz_target: XAmzTargetGetLicenseConversionTaskOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLicenseConversionTaskErrorBody]:
        """Gets information about the specified license type conversion task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicenseConversionTask"),
            headers=[
                param[XAmzTargetGetLicenseConversionTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_license_conversion_task_error_mapper,
            request_options=request_options,
        )

    async def list_license_conversion_tasks(
        self,
        x_amz_target: XAmzTargetListLicenseConversionTasksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseConversionTasksErrorBody]:
        """Lists the license type conversion tasks for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseConversionTasks"),
            headers=[
                param[XAmzTargetListLicenseConversionTasksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_license_conversion_tasks_error_mapper,
            request_options=request_options,
        )
