from __future__ import annotations

from typing import Any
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
from ..errors.deregister_subscription_provider_error import (
    DeregisterSubscriptionProviderErrorBody,
    deregister_subscription_provider_error_mapper,
)
from ..errors.get_registered_subscription_provider_error import (
    GetRegisteredSubscriptionProviderErrorBody,
    get_registered_subscription_provider_error_mapper,
)
from ..errors.get_service_settings2_error import GetServiceSettings2ErrorBody, get_service_settings2_error_mapper
from ..errors.list_linux_subscription_instances_error import (
    ListLinuxSubscriptionInstancesErrorBody,
    list_linux_subscription_instances_error_mapper,
)
from ..errors.list_linux_subscriptions_error import (
    ListLinuxSubscriptionsErrorBody,
    list_linux_subscriptions_error_mapper,
)
from ..errors.list_registered_subscription_providers_error import (
    ListRegisteredSubscriptionProvidersErrorBody,
    list_registered_subscription_providers_error_mapper,
)
from ..errors.register_subscription_provider_error import (
    RegisterSubscriptionProviderErrorBody,
    register_subscription_provider_error_mapper,
)
from ..errors.update_service_settings2_error import (
    UpdateServiceSettings2ErrorBody,
    update_service_settings2_error_mapper,
)
from ..models.get_registered_subscription_provider_response import GetRegisteredSubscriptionProviderResponse
from ..models.license_manager_linux_subscriptions_get_service_settings_response import (
    LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse,
)
from ..models.license_manager_linux_subscriptions_update_service_settings_response import (
    LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse,
)
from ..models.list_linux_subscription_instances_response import ListLinuxSubscriptionInstancesResponse
from ..models.list_linux_subscriptions_response import ListLinuxSubscriptionsResponse
from ..models.list_registered_subscription_providers_response import ListRegisteredSubscriptionProvidersResponse
from ..models.register_subscription_provider_response import RegisterSubscriptionProviderResponse
from ..models.subscription_deregister_subscription_provider_request import (
    SubscriptionDeregisterSubscriptionProviderRequest,
    SubscriptionDeregisterSubscriptionProviderRequestDict,
)
from ..models.subscription_get_registered_subscription_provider_request import (
    SubscriptionGetRegisteredSubscriptionProviderRequest,
    SubscriptionGetRegisteredSubscriptionProviderRequestDict,
)
from ..models.subscription_list_linux_subscription_instances_request import (
    SubscriptionListLinuxSubscriptionInstancesRequest,
    SubscriptionListLinuxSubscriptionInstancesRequestDict,
)
from ..models.subscription_list_linux_subscriptions_request import (
    SubscriptionListLinuxSubscriptionsRequest,
    SubscriptionListLinuxSubscriptionsRequestDict,
)
from ..models.subscription_list_registered_subscription_providers_request import (
    SubscriptionListRegisteredSubscriptionProvidersRequest,
    SubscriptionListRegisteredSubscriptionProvidersRequestDict,
)
from ..models.subscription_register_subscription_provider_request import (
    SubscriptionRegisterSubscriptionProviderRequest,
    SubscriptionRegisterSubscriptionProviderRequestDict,
)
from ..models.subscription_update_service_settings_request import (
    SubscriptionUpdateServiceSettingsRequest,
    SubscriptionUpdateServiceSettingsRequestDict,
)
from ..server.server import Server


class SubscriptionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SubscriptionApiWithRawResponse(client, server, auth)

    def deregister_subscription_provider(
        self,
        *,
        body: (
            SubscriptionDeregisterSubscriptionProviderRequest
            | SubscriptionDeregisterSubscriptionProviderRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Remove a third-party subscription provider from the Bring Your Own License (BYOL) subscriptions registered to
        your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ThrottlingException; ValidationException
                ``error`` is ``LicenseManagerLinuxSubscriptionsResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.deregister_subscription_provider(body=body, request_options=request_options)
        )

    def get_registered_subscription_provider(
        self,
        *,
        body: (
            SubscriptionGetRegisteredSubscriptionProviderRequest
            | SubscriptionGetRegisteredSubscriptionProviderRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRegisteredSubscriptionProviderResponse:
        """Get details for a Bring Your Own License (BYOL) subscription that's registered to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ThrottlingException; ValidationException
                ``error`` is ``LicenseManagerLinuxSubscriptionsResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_registered_subscription_provider(body=body, request_options=request_options)
        )

    def get_service_settings2(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse:
        """Lists the Linux subscriptions service settings for your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_service_settings2(request_options=request_options))

    def list_linux_subscription_instances(
        self,
        *,
        body: (
            SubscriptionListLinuxSubscriptionInstancesRequest
            | SubscriptionListLinuxSubscriptionInstancesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLinuxSubscriptionInstancesResponse:
        """Lists the running Amazon EC2 instances that were discovered with commercial Linux subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_linux_subscription_instances(body=body, request_options=request_options)
        )

    def list_linux_subscriptions(
        self,
        *,
        body: SubscriptionListLinuxSubscriptionsRequest | SubscriptionListLinuxSubscriptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLinuxSubscriptionsResponse:
        """Lists the Linux subscriptions that have been discovered. If you have linked your organization, the returned
        results will include data aggregated across your accounts in Organizations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_linux_subscriptions(body=body, request_options=request_options))

    def list_registered_subscription_providers(
        self,
        *,
        body: (
            SubscriptionListRegisteredSubscriptionProvidersRequest
            | SubscriptionListRegisteredSubscriptionProvidersRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRegisteredSubscriptionProvidersResponse:
        """List Bring Your Own License (BYOL) subscription registration resources for your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_registered_subscription_providers(body=body, request_options=request_options)
        )

    def register_subscription_provider(
        self,
        *,
        body: (
            SubscriptionRegisterSubscriptionProviderRequest | SubscriptionRegisterSubscriptionProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterSubscriptionProviderResponse:
        """Register the supported third-party subscription provider for your Bring Your Own License (BYOL) subscription.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.register_subscription_provider(body=body, request_options=request_options)
        )

    def update_service_settings2(
        self,
        *,
        body: SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse:
        """Updates the service settings for Linux subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_service_settings2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SubscriptionApiWithRawResponse:
        return self._with_raw_response


class AsyncSubscriptionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSubscriptionApiWithRawResponse(client, server, auth)

    async def deregister_subscription_provider(
        self,
        *,
        body: (
            SubscriptionDeregisterSubscriptionProviderRequest
            | SubscriptionDeregisterSubscriptionProviderRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Remove a third-party subscription provider from the Bring Your Own License (BYOL) subscriptions registered to
        your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ThrottlingException; ValidationException
                ``error`` is ``LicenseManagerLinuxSubscriptionsResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.deregister_subscription_provider(body=body, request_options=request_options)
        )

    async def get_registered_subscription_provider(
        self,
        *,
        body: (
            SubscriptionGetRegisteredSubscriptionProviderRequest
            | SubscriptionGetRegisteredSubscriptionProviderRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRegisteredSubscriptionProviderResponse:
        """Get details for a Bring Your Own License (BYOL) subscription that's registered to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ThrottlingException; ValidationException
                ``error`` is ``LicenseManagerLinuxSubscriptionsResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_registered_subscription_provider(
                body=body, request_options=request_options
            ),
        )

    async def get_service_settings2(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse:
        """Lists the Linux subscriptions service settings for your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_service_settings2(request_options=request_options))

    async def list_linux_subscription_instances(
        self,
        *,
        body: (
            SubscriptionListLinuxSubscriptionInstancesRequest
            | SubscriptionListLinuxSubscriptionInstancesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLinuxSubscriptionInstancesResponse:
        """Lists the running Amazon EC2 instances that were discovered with commercial Linux subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_linux_subscription_instances(body=body, request_options=request_options)
        )

    async def list_linux_subscriptions(
        self,
        *,
        body: SubscriptionListLinuxSubscriptionsRequest | SubscriptionListLinuxSubscriptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLinuxSubscriptionsResponse:
        """Lists the Linux subscriptions that have been discovered. If you have linked your organization, the returned
        results will include data aggregated across your accounts in Organizations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_linux_subscriptions(body=body, request_options=request_options)
        )

    async def list_registered_subscription_providers(
        self,
        *,
        body: (
            SubscriptionListRegisteredSubscriptionProvidersRequest
            | SubscriptionListRegisteredSubscriptionProvidersRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRegisteredSubscriptionProvidersResponse:
        """List Bring Your Own License (BYOL) subscription registration resources for your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_registered_subscription_providers(
                body=body, request_options=request_options
            ),
        )

    async def register_subscription_provider(
        self,
        *,
        body: (
            SubscriptionRegisterSubscriptionProviderRequest | SubscriptionRegisterSubscriptionProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterSubscriptionProviderResponse:
        """Register the supported third-party subscription provider for your Bring Your Own License (BYOL) subscription.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.register_subscription_provider(body=body, request_options=request_options)
        )

    async def update_service_settings2(
        self,
        *,
        body: SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse:
        """Updates the service settings for Linux subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_service_settings2(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSubscriptionApiWithRawResponse:
        return self._with_raw_response


class SubscriptionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def deregister_subscription_provider(
        self,
        *,
        body: (
            SubscriptionDeregisterSubscriptionProviderRequest
            | SubscriptionDeregisterSubscriptionProviderRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeregisterSubscriptionProviderErrorBody]:
        """Remove a third-party subscription provider from the Bring Your Own License (BYOL) subscriptions registered to
        your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/DeregisterSubscriptionProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SubscriptionDeregisterSubscriptionProviderRequest
                    | SubscriptionDeregisterSubscriptionProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=deregister_subscription_provider_error_mapper,
            request_options=request_options,
        )

    def get_registered_subscription_provider(
        self,
        *,
        body: (
            SubscriptionGetRegisteredSubscriptionProviderRequest
            | SubscriptionGetRegisteredSubscriptionProviderRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRegisteredSubscriptionProviderResponse, GetRegisteredSubscriptionProviderErrorBody]:
        """Get details for a Bring Your Own License (BYOL) subscription that's registered to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/GetRegisteredSubscriptionProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SubscriptionGetRegisteredSubscriptionProviderRequest
                    | SubscriptionGetRegisteredSubscriptionProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRegisteredSubscriptionProviderResponse],
            error_mapper=get_registered_subscription_provider_error_mapper,
            request_options=request_options,
        )

    def get_service_settings2(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse, GetServiceSettings2ErrorBody]:
        """Lists the Linux subscriptions service settings for your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/GetServiceSettings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse],
            error_mapper=get_service_settings2_error_mapper,
            request_options=request_options,
        )

    def list_linux_subscription_instances(
        self,
        *,
        body: (
            SubscriptionListLinuxSubscriptionInstancesRequest
            | SubscriptionListLinuxSubscriptionInstancesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLinuxSubscriptionInstancesResponse, ListLinuxSubscriptionInstancesErrorBody]:
        """Lists the running Amazon EC2 instances that were discovered with commercial Linux subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/ListLinuxSubscriptionInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SubscriptionListLinuxSubscriptionInstancesRequest
                    | SubscriptionListLinuxSubscriptionInstancesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLinuxSubscriptionInstancesResponse],
            error_mapper=list_linux_subscription_instances_error_mapper,
            request_options=request_options,
        )

    def list_linux_subscriptions(
        self,
        *,
        body: SubscriptionListLinuxSubscriptionsRequest | SubscriptionListLinuxSubscriptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLinuxSubscriptionsResponse, ListLinuxSubscriptionsErrorBody]:
        """Lists the Linux subscriptions that have been discovered. If you have linked your organization, the returned
        results will include data aggregated across your accounts in Organizations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/ListLinuxSubscriptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SubscriptionListLinuxSubscriptionsRequest | SubscriptionListLinuxSubscriptionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLinuxSubscriptionsResponse],
            error_mapper=list_linux_subscriptions_error_mapper,
            request_options=request_options,
        )

    def list_registered_subscription_providers(
        self,
        *,
        body: (
            SubscriptionListRegisteredSubscriptionProvidersRequest
            | SubscriptionListRegisteredSubscriptionProvidersRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRegisteredSubscriptionProvidersResponse, ListRegisteredSubscriptionProvidersErrorBody]:
        """List Bring Your Own License (BYOL) subscription registration resources for your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/ListRegisteredSubscriptionProviders"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SubscriptionListRegisteredSubscriptionProvidersRequest
                    | SubscriptionListRegisteredSubscriptionProvidersRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRegisteredSubscriptionProvidersResponse],
            error_mapper=list_registered_subscription_providers_error_mapper,
            request_options=request_options,
        )

    def register_subscription_provider(
        self,
        *,
        body: (
            SubscriptionRegisterSubscriptionProviderRequest | SubscriptionRegisterSubscriptionProviderRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterSubscriptionProviderResponse, RegisterSubscriptionProviderErrorBody]:
        """Register the supported third-party subscription provider for your Bring Your Own License (BYOL) subscription.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/RegisterSubscriptionProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SubscriptionRegisterSubscriptionProviderRequest
                    | SubscriptionRegisterSubscriptionProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterSubscriptionProviderResponse],
            error_mapper=register_subscription_provider_error_mapper,
            request_options=request_options,
        )

    def update_service_settings2(
        self,
        *,
        body: SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse, UpdateServiceSettings2ErrorBody]:
        """Updates the service settings for Linux subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/UpdateServiceSettings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse],
            error_mapper=update_service_settings2_error_mapper,
            request_options=request_options,
        )


class AsyncSubscriptionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def deregister_subscription_provider(
        self,
        *,
        body: (
            SubscriptionDeregisterSubscriptionProviderRequest
            | SubscriptionDeregisterSubscriptionProviderRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeregisterSubscriptionProviderErrorBody]:
        """Remove a third-party subscription provider from the Bring Your Own License (BYOL) subscriptions registered to
        your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/DeregisterSubscriptionProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SubscriptionDeregisterSubscriptionProviderRequest
                    | SubscriptionDeregisterSubscriptionProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=deregister_subscription_provider_error_mapper,
            request_options=request_options,
        )

    async def get_registered_subscription_provider(
        self,
        *,
        body: (
            SubscriptionGetRegisteredSubscriptionProviderRequest
            | SubscriptionGetRegisteredSubscriptionProviderRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRegisteredSubscriptionProviderResponse, GetRegisteredSubscriptionProviderErrorBody]:
        """Get details for a Bring Your Own License (BYOL) subscription that's registered to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/GetRegisteredSubscriptionProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SubscriptionGetRegisteredSubscriptionProviderRequest
                    | SubscriptionGetRegisteredSubscriptionProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRegisteredSubscriptionProviderResponse],
            error_mapper=get_registered_subscription_provider_error_mapper,
            request_options=request_options,
        )

    async def get_service_settings2(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse, GetServiceSettings2ErrorBody]:
        """Lists the Linux subscriptions service settings for your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/GetServiceSettings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse],
            error_mapper=get_service_settings2_error_mapper,
            request_options=request_options,
        )

    async def list_linux_subscription_instances(
        self,
        *,
        body: (
            SubscriptionListLinuxSubscriptionInstancesRequest
            | SubscriptionListLinuxSubscriptionInstancesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLinuxSubscriptionInstancesResponse, ListLinuxSubscriptionInstancesErrorBody]:
        """Lists the running Amazon EC2 instances that were discovered with commercial Linux subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/ListLinuxSubscriptionInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SubscriptionListLinuxSubscriptionInstancesRequest
                    | SubscriptionListLinuxSubscriptionInstancesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLinuxSubscriptionInstancesResponse],
            error_mapper=list_linux_subscription_instances_error_mapper,
            request_options=request_options,
        )

    async def list_linux_subscriptions(
        self,
        *,
        body: SubscriptionListLinuxSubscriptionsRequest | SubscriptionListLinuxSubscriptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLinuxSubscriptionsResponse, ListLinuxSubscriptionsErrorBody]:
        """Lists the Linux subscriptions that have been discovered. If you have linked your organization, the returned
        results will include data aggregated across your accounts in Organizations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/ListLinuxSubscriptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SubscriptionListLinuxSubscriptionsRequest | SubscriptionListLinuxSubscriptionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLinuxSubscriptionsResponse],
            error_mapper=list_linux_subscriptions_error_mapper,
            request_options=request_options,
        )

    async def list_registered_subscription_providers(
        self,
        *,
        body: (
            SubscriptionListRegisteredSubscriptionProvidersRequest
            | SubscriptionListRegisteredSubscriptionProvidersRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRegisteredSubscriptionProvidersResponse, ListRegisteredSubscriptionProvidersErrorBody]:
        """List Bring Your Own License (BYOL) subscription registration resources for your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/ListRegisteredSubscriptionProviders"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SubscriptionListRegisteredSubscriptionProvidersRequest
                    | SubscriptionListRegisteredSubscriptionProvidersRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRegisteredSubscriptionProvidersResponse],
            error_mapper=list_registered_subscription_providers_error_mapper,
            request_options=request_options,
        )

    async def register_subscription_provider(
        self,
        *,
        body: (
            SubscriptionRegisterSubscriptionProviderRequest | SubscriptionRegisterSubscriptionProviderRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterSubscriptionProviderResponse, RegisterSubscriptionProviderErrorBody]:
        """Register the supported third-party subscription provider for your Bring Your Own License (BYOL) subscription.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/RegisterSubscriptionProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SubscriptionRegisterSubscriptionProviderRequest
                    | SubscriptionRegisterSubscriptionProviderRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterSubscriptionProviderResponse],
            error_mapper=register_subscription_provider_error_mapper,
            request_options=request_options,
        )

    async def update_service_settings2(
        self,
        *,
        body: SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse, UpdateServiceSettings2ErrorBody]:
        """Updates the service settings for Linux subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/subscription/UpdateServiceSettings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse],
            error_mapper=update_service_settings2_error_mapper,
            request_options=request_options,
        )
