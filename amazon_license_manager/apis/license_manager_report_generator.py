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
from ..errors.create_license_manager_report_generator_error import (
    CreateLicenseManagerReportGeneratorErrorBody,
    create_license_manager_report_generator_error_mapper,
)
from ..errors.delete_license_manager_report_generator_error import (
    DeleteLicenseManagerReportGeneratorErrorBody,
    delete_license_manager_report_generator_error_mapper,
)
from ..errors.get_license_manager_report_generator_error import (
    GetLicenseManagerReportGeneratorErrorBody,
    get_license_manager_report_generator_error_mapper,
)
from ..errors.list_license_manager_report_generators_error import (
    ListLicenseManagerReportGeneratorsErrorBody,
    list_license_manager_report_generators_error_mapper,
)
from ..errors.update_license_manager_report_generator_error import (
    UpdateLicenseManagerReportGeneratorErrorBody,
    update_license_manager_report_generator_error_mapper,
)
from ..models.enums.x_amz_target_aws_license_manager_license_manager_report_generator_api import (
    XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApiOrStr,
)
from ..models.enums.x_amz_target_delete_license_manager_report_generator import (
    XAmzTargetDeleteLicenseManagerReportGeneratorOrStr,
)
from ..models.enums.x_amz_target_get_license_manager_report_generator import (
    XAmzTargetGetLicenseManagerReportGeneratorOrStr,
)
from ..models.enums.x_amz_target_list_license_manager_report_generators import (
    XAmzTargetListLicenseManagerReportGeneratorsOrStr,
)
from ..models.enums.x_amz_target_update_license_manager_report_generator import (
    XAmzTargetUpdateLicenseManagerReportGeneratorOrStr,
)
from ..server.server import Server


class LicenseManagerReportGenerator:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LicenseManagerReportGeneratorWithRawResponse(client, server, auth)

    def create_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a report generator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ResourceNotFoundException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_license_manager_report_generator(
                x_amz_target, request_options=request_options
            ),
        )

    def delete_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetDeleteLicenseManagerReportGeneratorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified report generator. This action deletes the report generator, which stops it from
        generating future reports. The action cannot be reversed. It has no effect on the previous reports from this
        generator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ResourceNotFoundException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_license_manager_report_generator(
                x_amz_target, request_options=request_options
            ),
        )

    def get_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetGetLicenseManagerReportGeneratorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the specified report generator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ResourceNotFoundException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_license_manager_report_generator(x_amz_target, request_options=request_options)
        )

    def list_license_manager_report_generators(
        self,
        x_amz_target: XAmzTargetListLicenseManagerReportGeneratorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the report generators for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ResourceNotFoundException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_license_manager_report_generators(
                x_amz_target, request_options=request_options
            ),
        )

    def update_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetUpdateLicenseManagerReportGeneratorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a report generator. After you make changes to a report generator, it starts generating new reports
        within 60 minutes of being updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ResourceNotFoundException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_license_manager_report_generator(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> LicenseManagerReportGeneratorWithRawResponse:
        return self._with_raw_response


class AsyncLicenseManagerReportGenerator:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLicenseManagerReportGeneratorWithRawResponse(client, server, auth)

    async def create_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a report generator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ResourceNotFoundException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_license_manager_report_generator(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetDeleteLicenseManagerReportGeneratorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified report generator. This action deletes the report generator, which stops it from
        generating future reports. The action cannot be reversed. It has no effect on the previous reports from this
        generator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ResourceNotFoundException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_license_manager_report_generator(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetGetLicenseManagerReportGeneratorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the specified report generator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ResourceNotFoundException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_license_manager_report_generator(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_license_manager_report_generators(
        self,
        x_amz_target: XAmzTargetListLicenseManagerReportGeneratorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the report generators for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ResourceNotFoundException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_license_manager_report_generators(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetUpdateLicenseManagerReportGeneratorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a report generator. After you make changes to a report generator, it starts generating new reports
        within 60 minutes of being updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ResourceNotFoundException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_license_manager_report_generator(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLicenseManagerReportGeneratorWithRawResponse:
        return self._with_raw_response


class LicenseManagerReportGeneratorWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLicenseManagerReportGeneratorErrorBody]:
        """Creates a report generator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicenseManagerReportGenerator"),
            headers=[
                param[XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_license_manager_report_generator_error_mapper,
            request_options=request_options,
        )

    def delete_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetDeleteLicenseManagerReportGeneratorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLicenseManagerReportGeneratorErrorBody]:
        """Deletes the specified report generator. This action deletes the report generator, which stops it from
        generating future reports. The action cannot be reversed. It has no effect on the previous reports from this
        generator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLicenseManagerReportGenerator"),
            headers=[
                param[XAmzTargetDeleteLicenseManagerReportGeneratorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_license_manager_report_generator_error_mapper,
            request_options=request_options,
        )

    def get_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetGetLicenseManagerReportGeneratorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLicenseManagerReportGeneratorErrorBody]:
        """Gets information about the specified report generator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicenseManagerReportGenerator"),
            headers=[
                param[XAmzTargetGetLicenseManagerReportGeneratorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_license_manager_report_generator_error_mapper,
            request_options=request_options,
        )

    def list_license_manager_report_generators(
        self,
        x_amz_target: XAmzTargetListLicenseManagerReportGeneratorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseManagerReportGeneratorsErrorBody]:
        """Lists the report generators for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseManagerReportGenerators"),
            headers=[
                param[XAmzTargetListLicenseManagerReportGeneratorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_license_manager_report_generators_error_mapper,
            request_options=request_options,
        )

    def update_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetUpdateLicenseManagerReportGeneratorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLicenseManagerReportGeneratorErrorBody]:
        """Updates a report generator. After you make changes to a report generator, it starts generating new reports
        within 60 minutes of being updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLicenseManagerReportGenerator"),
            headers=[
                param[XAmzTargetUpdateLicenseManagerReportGeneratorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_license_manager_report_generator_error_mapper,
            request_options=request_options,
        )


class AsyncLicenseManagerReportGeneratorWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLicenseManagerReportGeneratorErrorBody]:
        """Creates a report generator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicenseManagerReportGenerator"),
            headers=[
                param[XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_license_manager_report_generator_error_mapper,
            request_options=request_options,
        )

    async def delete_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetDeleteLicenseManagerReportGeneratorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLicenseManagerReportGeneratorErrorBody]:
        """Deletes the specified report generator. This action deletes the report generator, which stops it from
        generating future reports. The action cannot be reversed. It has no effect on the previous reports from this
        generator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLicenseManagerReportGenerator"),
            headers=[
                param[XAmzTargetDeleteLicenseManagerReportGeneratorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_license_manager_report_generator_error_mapper,
            request_options=request_options,
        )

    async def get_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetGetLicenseManagerReportGeneratorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLicenseManagerReportGeneratorErrorBody]:
        """Gets information about the specified report generator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicenseManagerReportGenerator"),
            headers=[
                param[XAmzTargetGetLicenseManagerReportGeneratorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_license_manager_report_generator_error_mapper,
            request_options=request_options,
        )

    async def list_license_manager_report_generators(
        self,
        x_amz_target: XAmzTargetListLicenseManagerReportGeneratorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseManagerReportGeneratorsErrorBody]:
        """Lists the report generators for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseManagerReportGenerators"),
            headers=[
                param[XAmzTargetListLicenseManagerReportGeneratorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_license_manager_report_generators_error_mapper,
            request_options=request_options,
        )

    async def update_license_manager_report_generator(
        self,
        x_amz_target: XAmzTargetUpdateLicenseManagerReportGeneratorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLicenseManagerReportGeneratorErrorBody]:
        """Updates a report generator. After you make changes to a report generator, it starts generating new reports
        within 60 minutes of being updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLicenseManagerReportGenerator"),
            headers=[
                param[XAmzTargetUpdateLicenseManagerReportGeneratorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_license_manager_report_generator_error_mapper,
            request_options=request_options,
        )
