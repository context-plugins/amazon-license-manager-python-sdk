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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_license_server_endpoint_error import (
    CreateLicenseServerEndpointErrorBody,
    create_license_server_endpoint_error_mapper,
)
from ..errors.delete_license_server_endpoint_error import (
    DeleteLicenseServerEndpointErrorBody,
    delete_license_server_endpoint_error_mapper,
)
from ..errors.list_license_server_endpoints_error import (
    ListLicenseServerEndpointsErrorBody,
    list_license_server_endpoints_error_mapper,
)
from ..models.create_license_server_endpoint_response import CreateLicenseServerEndpointResponse
from ..models.delete_license_server_endpoint_response import DeleteLicenseServerEndpointResponse
from ..models.license_server_create_license_server_endpoint_request import (
    LicenseServerCreateLicenseServerEndpointRequest,
    LicenseServerCreateLicenseServerEndpointRequestDict,
)
from ..models.license_server_delete_license_server_endpoint_request import (
    LicenseServerDeleteLicenseServerEndpointRequest,
    LicenseServerDeleteLicenseServerEndpointRequestDict,
)
from ..models.license_server_list_license_server_endpoints_request import (
    LicenseServerListLicenseServerEndpointsRequest,
    LicenseServerListLicenseServerEndpointsRequestDict,
)
from ..models.list_license_server_endpoints_response import ListLicenseServerEndpointsResponse
from ..server.server import Server


class LicenseServerApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LicenseServerApiWithRawResponse(client, server, auth)

    def create_license_server_endpoint(
        self,
        *,
        body: (
            LicenseServerCreateLicenseServerEndpointRequest | LicenseServerCreateLicenseServerEndpointRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateLicenseServerEndpointResponse:
        """Creates a network endpoint for the Remote Desktop Services (RDS) license server.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ServiceQuotaExceededException; ThrottlingException; ValidationException
                ConflictException; InternalServerException ResourceNotFoundException ``error`` is
                ``LicenseManagerUserSubscriptionsAccessDeniedException |
                LicenseManagerUserSubscriptionsResourceNotFoundException |
                LicenseManagerUserSubscriptionsConflictException | RawError``."""
        return unwrap(
            self._with_raw_response.create_license_server_endpoint(body=body, request_options=request_options)
        )

    def delete_license_server_endpoint(
        self,
        *,
        body: (
            LicenseServerDeleteLicenseServerEndpointRequest | LicenseServerDeleteLicenseServerEndpointRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteLicenseServerEndpointResponse:
        """Deletes a LicenseServerEndpoint resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ServiceQuotaExceededException; ThrottlingException; ValidationException
                ConflictException; InternalServerException ResourceNotFoundException ``error`` is
                ``LicenseManagerUserSubscriptionsAccessDeniedException |
                LicenseManagerUserSubscriptionsResourceNotFoundException |
                LicenseManagerUserSubscriptionsConflictException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_license_server_endpoint(body=body, request_options=request_options)
        )

    def list_license_server_endpoints(
        self,
        *,
        body: (
            LicenseServerListLicenseServerEndpointsRequest | LicenseServerListLicenseServerEndpointsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLicenseServerEndpointsResponse:
        """List the Remote Desktop Services (RDS) License Server endpoints

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ServiceQuotaExceededException; ThrottlingException; ValidationException
                ConflictException; InternalServerException ``error`` is
                ``LicenseManagerUserSubscriptionsAccessDeniedException |
                LicenseManagerUserSubscriptionsConflictException | RawError``."""
        return unwrap(self._with_raw_response.list_license_server_endpoints(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> LicenseServerApiWithRawResponse:
        return self._with_raw_response


class AsyncLicenseServerApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLicenseServerApiWithRawResponse(client, server, auth)

    async def create_license_server_endpoint(
        self,
        *,
        body: (
            LicenseServerCreateLicenseServerEndpointRequest | LicenseServerCreateLicenseServerEndpointRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateLicenseServerEndpointResponse:
        """Creates a network endpoint for the Remote Desktop Services (RDS) license server.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ServiceQuotaExceededException; ThrottlingException; ValidationException
                ConflictException; InternalServerException ResourceNotFoundException ``error`` is
                ``LicenseManagerUserSubscriptionsAccessDeniedException |
                LicenseManagerUserSubscriptionsResourceNotFoundException |
                LicenseManagerUserSubscriptionsConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_license_server_endpoint(body=body, request_options=request_options)
        )

    async def delete_license_server_endpoint(
        self,
        *,
        body: (
            LicenseServerDeleteLicenseServerEndpointRequest | LicenseServerDeleteLicenseServerEndpointRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteLicenseServerEndpointResponse:
        """Deletes a LicenseServerEndpoint resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ServiceQuotaExceededException; ThrottlingException; ValidationException
                ConflictException; InternalServerException ResourceNotFoundException ``error`` is
                ``LicenseManagerUserSubscriptionsAccessDeniedException |
                LicenseManagerUserSubscriptionsResourceNotFoundException |
                LicenseManagerUserSubscriptionsConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_license_server_endpoint(body=body, request_options=request_options)
        )

    async def list_license_server_endpoints(
        self,
        *,
        body: (
            LicenseServerListLicenseServerEndpointsRequest | LicenseServerListLicenseServerEndpointsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLicenseServerEndpointsResponse:
        """List the Remote Desktop Services (RDS) License Server endpoints

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ServiceQuotaExceededException; ThrottlingException; ValidationException
                ConflictException; InternalServerException ``error`` is
                ``LicenseManagerUserSubscriptionsAccessDeniedException |
                LicenseManagerUserSubscriptionsConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_license_server_endpoints(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLicenseServerApiWithRawResponse:
        return self._with_raw_response


class LicenseServerApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_license_server_endpoint(
        self,
        *,
        body: (
            LicenseServerCreateLicenseServerEndpointRequest | LicenseServerCreateLicenseServerEndpointRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLicenseServerEndpointResponse, CreateLicenseServerEndpointErrorBody]:
        """Creates a network endpoint for the Remote Desktop Services (RDS) license server.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/license-server/CreateLicenseServerEndpoint"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    LicenseServerCreateLicenseServerEndpointRequest
                    | LicenseServerCreateLicenseServerEndpointRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateLicenseServerEndpointResponse],
            error_mapper=create_license_server_endpoint_error_mapper,
            request_options=request_options,
        )

    def delete_license_server_endpoint(
        self,
        *,
        body: (
            LicenseServerDeleteLicenseServerEndpointRequest | LicenseServerDeleteLicenseServerEndpointRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteLicenseServerEndpointResponse, DeleteLicenseServerEndpointErrorBody]:
        """Deletes a LicenseServerEndpoint resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/license-server/DeleteLicenseServerEndpoint"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    LicenseServerDeleteLicenseServerEndpointRequest
                    | LicenseServerDeleteLicenseServerEndpointRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteLicenseServerEndpointResponse],
            error_mapper=delete_license_server_endpoint_error_mapper,
            request_options=request_options,
        )

    def list_license_server_endpoints(
        self,
        *,
        body: (
            LicenseServerListLicenseServerEndpointsRequest | LicenseServerListLicenseServerEndpointsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLicenseServerEndpointsResponse, ListLicenseServerEndpointsErrorBody]:
        """List the Remote Desktop Services (RDS) License Server endpoints

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/license-server/ListLicenseServerEndpoints"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    LicenseServerListLicenseServerEndpointsRequest
                    | LicenseServerListLicenseServerEndpointsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLicenseServerEndpointsResponse],
            error_mapper=list_license_server_endpoints_error_mapper,
            request_options=request_options,
        )


class AsyncLicenseServerApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_license_server_endpoint(
        self,
        *,
        body: (
            LicenseServerCreateLicenseServerEndpointRequest | LicenseServerCreateLicenseServerEndpointRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLicenseServerEndpointResponse, CreateLicenseServerEndpointErrorBody]:
        """Creates a network endpoint for the Remote Desktop Services (RDS) license server.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/license-server/CreateLicenseServerEndpoint"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    LicenseServerCreateLicenseServerEndpointRequest
                    | LicenseServerCreateLicenseServerEndpointRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateLicenseServerEndpointResponse],
            error_mapper=create_license_server_endpoint_error_mapper,
            request_options=request_options,
        )

    async def delete_license_server_endpoint(
        self,
        *,
        body: (
            LicenseServerDeleteLicenseServerEndpointRequest | LicenseServerDeleteLicenseServerEndpointRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteLicenseServerEndpointResponse, DeleteLicenseServerEndpointErrorBody]:
        """Deletes a LicenseServerEndpoint resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/license-server/DeleteLicenseServerEndpoint"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    LicenseServerDeleteLicenseServerEndpointRequest
                    | LicenseServerDeleteLicenseServerEndpointRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteLicenseServerEndpointResponse],
            error_mapper=delete_license_server_endpoint_error_mapper,
            request_options=request_options,
        )

    async def list_license_server_endpoints(
        self,
        *,
        body: (
            LicenseServerListLicenseServerEndpointsRequest | LicenseServerListLicenseServerEndpointsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLicenseServerEndpointsResponse, ListLicenseServerEndpointsErrorBody]:
        """List the Remote Desktop Services (RDS) License Server endpoints

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/license-server/ListLicenseServerEndpoints"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    LicenseServerListLicenseServerEndpointsRequest
                    | LicenseServerListLicenseServerEndpointsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLicenseServerEndpointsResponse],
            error_mapper=list_license_server_endpoints_error_mapper,
            request_options=request_options,
        )
