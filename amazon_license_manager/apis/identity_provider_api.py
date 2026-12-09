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
from ..errors.deregister_identity_provider_error import (
    DeregisterIdentityProviderErrorBody,
    deregister_identity_provider_error_mapper,
)
from ..errors.list_identity_providers_error import ListIdentityProvidersErrorBody, list_identity_providers_error_mapper
from ..errors.register_identity_provider_error import (
    RegisterIdentityProviderErrorBody,
    register_identity_provider_error_mapper,
)
from ..errors.update_identity_provider_settings_error import (
    UpdateIdentityProviderSettingsErrorBody,
    update_identity_provider_settings_error_mapper,
)
from ..models.deregister_identity_provider_response import DeregisterIdentityProviderResponse
from ..models.identity_provider_deregister_identity_provider_request import (
    IdentityProviderDeregisterIdentityProviderRequest,
    IdentityProviderDeregisterIdentityProviderRequestDict,
)
from ..models.identity_provider_list_identity_providers_request import (
    IdentityProviderListIdentityProvidersRequest,
    IdentityProviderListIdentityProvidersRequestDict,
)
from ..models.identity_provider_register_identity_provider_request import (
    IdentityProviderRegisterIdentityProviderRequest,
    IdentityProviderRegisterIdentityProviderRequestDict,
)
from ..models.identity_provider_update_identity_provider_settings_request import (
    IdentityProviderUpdateIdentityProviderSettingsRequest,
    IdentityProviderUpdateIdentityProviderSettingsRequestDict,
)
from ..models.list_identity_providers_response import ListIdentityProvidersResponse
from ..models.register_identity_provider_response import RegisterIdentityProviderResponse
from ..models.update_identity_provider_settings_response import UpdateIdentityProviderSettingsResponse
from ..server.server import Server


class IdentityProviderApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IdentityProviderApiWithRawResponse(client, server, auth)

    def deregister_identity_provider(
        self,
        *,
        body: (
            IdentityProviderDeregisterIdentityProviderRequest
            | IdentityProviderDeregisterIdentityProviderRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeregisterIdentityProviderResponse:
        """Deregisters the Active Directory identity provider from License Manager user-based subscriptions.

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
        return unwrap(self._with_raw_response.deregister_identity_provider(body=body, request_options=request_options))

    def list_identity_providers(
        self,
        *,
        body: (
            IdentityProviderListIdentityProvidersRequest | IdentityProviderListIdentityProvidersRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIdentityProvidersResponse:
        """Lists the Active Directory identity providers for user-based subscriptions.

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
        return unwrap(self._with_raw_response.list_identity_providers(body=body, request_options=request_options))

    def register_identity_provider(
        self,
        *,
        body: (
            IdentityProviderRegisterIdentityProviderRequest | IdentityProviderRegisterIdentityProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterIdentityProviderResponse:
        """Registers an identity provider for user-based subscriptions.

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
        return unwrap(self._with_raw_response.register_identity_provider(body=body, request_options=request_options))

    def update_identity_provider_settings(
        self,
        *,
        body: (
            IdentityProviderUpdateIdentityProviderSettingsRequest
            | IdentityProviderUpdateIdentityProviderSettingsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateIdentityProviderSettingsResponse:
        """Updates additional product configuration settings for the registered identity provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ThrottlingException; ValidationException InternalServerException ``error``
                is ``LicenseManagerUserSubscriptionsAccessDeniedException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_identity_provider_settings(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> IdentityProviderApiWithRawResponse:
        return self._with_raw_response


class AsyncIdentityProviderApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIdentityProviderApiWithRawResponse(client, server, auth)

    async def deregister_identity_provider(
        self,
        *,
        body: (
            IdentityProviderDeregisterIdentityProviderRequest
            | IdentityProviderDeregisterIdentityProviderRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeregisterIdentityProviderResponse:
        """Deregisters the Active Directory identity provider from License Manager user-based subscriptions.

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
            await self._with_raw_response.deregister_identity_provider(body=body, request_options=request_options)
        )

    async def list_identity_providers(
        self,
        *,
        body: (
            IdentityProviderListIdentityProvidersRequest | IdentityProviderListIdentityProvidersRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIdentityProvidersResponse:
        """Lists the Active Directory identity providers for user-based subscriptions.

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
        return unwrap(await self._with_raw_response.list_identity_providers(body=body, request_options=request_options))

    async def register_identity_provider(
        self,
        *,
        body: (
            IdentityProviderRegisterIdentityProviderRequest | IdentityProviderRegisterIdentityProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterIdentityProviderResponse:
        """Registers an identity provider for user-based subscriptions.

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
            await self._with_raw_response.register_identity_provider(body=body, request_options=request_options)
        )

    async def update_identity_provider_settings(
        self,
        *,
        body: (
            IdentityProviderUpdateIdentityProviderSettingsRequest
            | IdentityProviderUpdateIdentityProviderSettingsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateIdentityProviderSettingsResponse:
        """Updates additional product configuration settings for the registered identity provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ThrottlingException; ValidationException InternalServerException ``error``
                is ``LicenseManagerUserSubscriptionsAccessDeniedException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_identity_provider_settings(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncIdentityProviderApiWithRawResponse:
        return self._with_raw_response


class IdentityProviderApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def deregister_identity_provider(
        self,
        *,
        body: (
            IdentityProviderDeregisterIdentityProviderRequest
            | IdentityProviderDeregisterIdentityProviderRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeregisterIdentityProviderResponse, DeregisterIdentityProviderErrorBody]:
        """Deregisters the Active Directory identity provider from License Manager user-based subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/identity-provider/DeregisterIdentityProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentityProviderDeregisterIdentityProviderRequest
                    | IdentityProviderDeregisterIdentityProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeregisterIdentityProviderResponse],
            error_mapper=deregister_identity_provider_error_mapper,
            request_options=request_options,
        )

    def list_identity_providers(
        self,
        *,
        body: (
            IdentityProviderListIdentityProvidersRequest | IdentityProviderListIdentityProvidersRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdentityProvidersResponse, ListIdentityProvidersErrorBody]:
        """Lists the Active Directory identity providers for user-based subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/identity-provider/ListIdentityProviders"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentityProviderListIdentityProvidersRequest | IdentityProviderListIdentityProvidersRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIdentityProvidersResponse],
            error_mapper=list_identity_providers_error_mapper,
            request_options=request_options,
        )

    def register_identity_provider(
        self,
        *,
        body: (
            IdentityProviderRegisterIdentityProviderRequest | IdentityProviderRegisterIdentityProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterIdentityProviderResponse, RegisterIdentityProviderErrorBody]:
        """Registers an identity provider for user-based subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/identity-provider/RegisterIdentityProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentityProviderRegisterIdentityProviderRequest
                    | IdentityProviderRegisterIdentityProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterIdentityProviderResponse],
            error_mapper=register_identity_provider_error_mapper,
            request_options=request_options,
        )

    def update_identity_provider_settings(
        self,
        *,
        body: (
            IdentityProviderUpdateIdentityProviderSettingsRequest
            | IdentityProviderUpdateIdentityProviderSettingsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIdentityProviderSettingsResponse, UpdateIdentityProviderSettingsErrorBody]:
        """Updates additional product configuration settings for the registered identity provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/identity-provider/UpdateIdentityProviderSettings"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentityProviderUpdateIdentityProviderSettingsRequest
                    | IdentityProviderUpdateIdentityProviderSettingsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateIdentityProviderSettingsResponse],
            error_mapper=update_identity_provider_settings_error_mapper,
            request_options=request_options,
        )


class AsyncIdentityProviderApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def deregister_identity_provider(
        self,
        *,
        body: (
            IdentityProviderDeregisterIdentityProviderRequest
            | IdentityProviderDeregisterIdentityProviderRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeregisterIdentityProviderResponse, DeregisterIdentityProviderErrorBody]:
        """Deregisters the Active Directory identity provider from License Manager user-based subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/identity-provider/DeregisterIdentityProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentityProviderDeregisterIdentityProviderRequest
                    | IdentityProviderDeregisterIdentityProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeregisterIdentityProviderResponse],
            error_mapper=deregister_identity_provider_error_mapper,
            request_options=request_options,
        )

    async def list_identity_providers(
        self,
        *,
        body: (
            IdentityProviderListIdentityProvidersRequest | IdentityProviderListIdentityProvidersRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdentityProvidersResponse, ListIdentityProvidersErrorBody]:
        """Lists the Active Directory identity providers for user-based subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/identity-provider/ListIdentityProviders"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                IdentityProviderListIdentityProvidersRequest | IdentityProviderListIdentityProvidersRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIdentityProvidersResponse],
            error_mapper=list_identity_providers_error_mapper,
            request_options=request_options,
        )

    async def register_identity_provider(
        self,
        *,
        body: (
            IdentityProviderRegisterIdentityProviderRequest | IdentityProviderRegisterIdentityProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterIdentityProviderResponse, RegisterIdentityProviderErrorBody]:
        """Registers an identity provider for user-based subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/identity-provider/RegisterIdentityProvider"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentityProviderRegisterIdentityProviderRequest
                    | IdentityProviderRegisterIdentityProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterIdentityProviderResponse],
            error_mapper=register_identity_provider_error_mapper,
            request_options=request_options,
        )

    async def update_identity_provider_settings(
        self,
        *,
        body: (
            IdentityProviderUpdateIdentityProviderSettingsRequest
            | IdentityProviderUpdateIdentityProviderSettingsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIdentityProviderSettingsResponse, UpdateIdentityProviderSettingsErrorBody]:
        """Updates additional product configuration settings for the registered identity provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/identity-provider/UpdateIdentityProviderSettings"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdentityProviderUpdateIdentityProviderSettingsRequest
                    | IdentityProviderUpdateIdentityProviderSettingsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateIdentityProviderSettingsResponse],
            error_mapper=update_identity_provider_settings_error_mapper,
            request_options=request_options,
        )
