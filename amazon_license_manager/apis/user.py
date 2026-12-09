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
from ..errors.associate_user_error import AssociateUserErrorBody, associate_user_error_mapper
from ..errors.disassociate_user_error import DisassociateUserErrorBody, disassociate_user_error_mapper
from ..errors.list_product_subscriptions_error import (
    ListProductSubscriptionsErrorBody,
    list_product_subscriptions_error_mapper,
)
from ..errors.list_user_associations_error import ListUserAssociationsErrorBody, list_user_associations_error_mapper
from ..errors.start_product_subscription_error import (
    StartProductSubscriptionErrorBody,
    start_product_subscription_error_mapper,
)
from ..errors.stop_product_subscription_error import (
    StopProductSubscriptionErrorBody,
    stop_product_subscription_error_mapper,
)
from ..models.associate_user_response import AssociateUserResponse
from ..models.disassociate_user_response import DisassociateUserResponse
from ..models.list_product_subscriptions_response import ListProductSubscriptionsResponse
from ..models.list_user_associations_response import ListUserAssociationsResponse
from ..models.start_product_subscription_response import StartProductSubscriptionResponse
from ..models.stop_product_subscription_response import StopProductSubscriptionResponse
from ..models.user_associate_user_request import UserAssociateUserRequest, UserAssociateUserRequestDict
from ..models.user_disassociate_user_request import UserDisassociateUserRequest, UserDisassociateUserRequestDict
from ..models.user_list_product_subscriptions_request import (
    UserListProductSubscriptionsRequest,
    UserListProductSubscriptionsRequestDict,
)
from ..models.user_list_user_associations_request import (
    UserListUserAssociationsRequest,
    UserListUserAssociationsRequestDict,
)
from ..models.user_start_product_subscription_request import (
    UserStartProductSubscriptionRequest,
    UserStartProductSubscriptionRequestDict,
)
from ..models.user_stop_product_subscription_request import (
    UserStopProductSubscriptionRequest,
    UserStopProductSubscriptionRequestDict,
)
from ..server.server import Server


class User:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UserWithRawResponse(client, server, auth)

    def associate_user(
        self,
        *,
        body: UserAssociateUserRequest | UserAssociateUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateUserResponse:
        """Associates the user to an EC2 instance to utilize user-based subscriptions. Your estimated bill for charges
        on the number of users and related costs will take 48 hours to appear for billing periods that haven't closed
        (marked as Pending billing status) in Amazon Web Services Billing. For more information, see Viewing your
        monthly charges in the Amazon Web Services Billing User Guide.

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
        return unwrap(self._with_raw_response.associate_user(body=body, request_options=request_options))

    def disassociate_user(
        self,
        *,
        body: UserDisassociateUserRequest | UserDisassociateUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisassociateUserResponse:
        """Disassociates the user from an EC2 instance providing user-based subscriptions.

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
        return unwrap(self._with_raw_response.disassociate_user(body=body, request_options=request_options))

    def list_product_subscriptions(
        self,
        *,
        body: UserListProductSubscriptionsRequest | UserListProductSubscriptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProductSubscriptionsResponse:
        """Lists the user-based subscription products available from an identity provider.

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
        return unwrap(self._with_raw_response.list_product_subscriptions(body=body, request_options=request_options))

    def list_user_associations(
        self,
        *,
        body: UserListUserAssociationsRequest | UserListUserAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListUserAssociationsResponse:
        """Lists user associations for an identity provider.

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
        return unwrap(self._with_raw_response.list_user_associations(body=body, request_options=request_options))

    def start_product_subscription(
        self,
        *,
        body: UserStartProductSubscriptionRequest | UserStartProductSubscriptionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartProductSubscriptionResponse:
        """Starts a product subscription for a user with the specified identity provider. Your estimated bill for
        charges on the number of users and related costs will take 48 hours to appear for billing periods that haven't
        closed (marked as Pending billing status) in Amazon Web Services Billing. For more information, see Viewing your
        monthly charges in the Amazon Web Services Billing User Guide.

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
        return unwrap(self._with_raw_response.start_product_subscription(body=body, request_options=request_options))

    def stop_product_subscription(
        self,
        *,
        body: UserStopProductSubscriptionRequest | UserStopProductSubscriptionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StopProductSubscriptionResponse:
        """Stops a product subscription for a user with the specified identity provider.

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
        return unwrap(self._with_raw_response.stop_product_subscription(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UserWithRawResponse:
        return self._with_raw_response


class AsyncUser:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUserWithRawResponse(client, server, auth)

    async def associate_user(
        self,
        *,
        body: UserAssociateUserRequest | UserAssociateUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateUserResponse:
        """Associates the user to an EC2 instance to utilize user-based subscriptions. Your estimated bill for charges
        on the number of users and related costs will take 48 hours to appear for billing periods that haven't closed
        (marked as Pending billing status) in Amazon Web Services Billing. For more information, see Viewing your
        monthly charges in the Amazon Web Services Billing User Guide.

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
        return unwrap(await self._with_raw_response.associate_user(body=body, request_options=request_options))

    async def disassociate_user(
        self,
        *,
        body: UserDisassociateUserRequest | UserDisassociateUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisassociateUserResponse:
        """Disassociates the user from an EC2 instance providing user-based subscriptions.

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
        return unwrap(await self._with_raw_response.disassociate_user(body=body, request_options=request_options))

    async def list_product_subscriptions(
        self,
        *,
        body: UserListProductSubscriptionsRequest | UserListProductSubscriptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProductSubscriptionsResponse:
        """Lists the user-based subscription products available from an identity provider.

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
            await self._with_raw_response.list_product_subscriptions(body=body, request_options=request_options)
        )

    async def list_user_associations(
        self,
        *,
        body: UserListUserAssociationsRequest | UserListUserAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListUserAssociationsResponse:
        """Lists user associations for an identity provider.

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
        return unwrap(await self._with_raw_response.list_user_associations(body=body, request_options=request_options))

    async def start_product_subscription(
        self,
        *,
        body: UserStartProductSubscriptionRequest | UserStartProductSubscriptionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartProductSubscriptionResponse:
        """Starts a product subscription for a user with the specified identity provider. Your estimated bill for
        charges on the number of users and related costs will take 48 hours to appear for billing periods that haven't
        closed (marked as Pending billing status) in Amazon Web Services Billing. For more information, see Viewing your
        monthly charges in the Amazon Web Services Billing User Guide.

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
            await self._with_raw_response.start_product_subscription(body=body, request_options=request_options)
        )

    async def stop_product_subscription(
        self,
        *,
        body: UserStopProductSubscriptionRequest | UserStopProductSubscriptionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StopProductSubscriptionResponse:
        """Stops a product subscription for a user with the specified identity provider.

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
            await self._with_raw_response.stop_product_subscription(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncUserWithRawResponse:
        return self._with_raw_response


class UserWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_user(
        self,
        *,
        body: UserAssociateUserRequest | UserAssociateUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateUserResponse, AssociateUserErrorBody]:
        """Associates the user to an EC2 instance to utilize user-based subscriptions. Your estimated bill for charges
        on the number of users and related costs will take 48 hours to appear for billing periods that haven't closed
        (marked as Pending billing status) in Amazon Web Services Billing. For more information, see Viewing your
        monthly charges in the Amazon Web Services Billing User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/user/AssociateUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserAssociateUserRequest | UserAssociateUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateUserResponse],
            error_mapper=associate_user_error_mapper,
            request_options=request_options,
        )

    def disassociate_user(
        self,
        *,
        body: UserDisassociateUserRequest | UserDisassociateUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateUserResponse, DisassociateUserErrorBody]:
        """Disassociates the user from an EC2 instance providing user-based subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/user/DisassociateUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserDisassociateUserRequest | UserDisassociateUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateUserResponse],
            error_mapper=disassociate_user_error_mapper,
            request_options=request_options,
        )

    def list_product_subscriptions(
        self,
        *,
        body: UserListProductSubscriptionsRequest | UserListProductSubscriptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProductSubscriptionsResponse, ListProductSubscriptionsErrorBody]:
        """Lists the user-based subscription products available from an identity provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/user/ListProductSubscriptions"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserListProductSubscriptionsRequest | UserListProductSubscriptionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProductSubscriptionsResponse],
            error_mapper=list_product_subscriptions_error_mapper,
            request_options=request_options,
        )

    def list_user_associations(
        self,
        *,
        body: UserListUserAssociationsRequest | UserListUserAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUserAssociationsResponse, ListUserAssociationsErrorBody]:
        """Lists user associations for an identity provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/user/ListUserAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserListUserAssociationsRequest | UserListUserAssociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListUserAssociationsResponse],
            error_mapper=list_user_associations_error_mapper,
            request_options=request_options,
        )

    def start_product_subscription(
        self,
        *,
        body: UserStartProductSubscriptionRequest | UserStartProductSubscriptionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartProductSubscriptionResponse, StartProductSubscriptionErrorBody]:
        """Starts a product subscription for a user with the specified identity provider. Your estimated bill for
        charges on the number of users and related costs will take 48 hours to appear for billing periods that haven't
        closed (marked as Pending billing status) in Amazon Web Services Billing. For more information, see Viewing your
        monthly charges in the Amazon Web Services Billing User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/user/StartProductSubscription"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserStartProductSubscriptionRequest | UserStartProductSubscriptionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartProductSubscriptionResponse],
            error_mapper=start_product_subscription_error_mapper,
            request_options=request_options,
        )

    def stop_product_subscription(
        self,
        *,
        body: UserStopProductSubscriptionRequest | UserStopProductSubscriptionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StopProductSubscriptionResponse, StopProductSubscriptionErrorBody]:
        """Stops a product subscription for a user with the specified identity provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/user/StopProductSubscription"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserStopProductSubscriptionRequest | UserStopProductSubscriptionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopProductSubscriptionResponse],
            error_mapper=stop_product_subscription_error_mapper,
            request_options=request_options,
        )


class AsyncUserWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_user(
        self,
        *,
        body: UserAssociateUserRequest | UserAssociateUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateUserResponse, AssociateUserErrorBody]:
        """Associates the user to an EC2 instance to utilize user-based subscriptions. Your estimated bill for charges
        on the number of users and related costs will take 48 hours to appear for billing periods that haven't closed
        (marked as Pending billing status) in Amazon Web Services Billing. For more information, see Viewing your
        monthly charges in the Amazon Web Services Billing User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/user/AssociateUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserAssociateUserRequest | UserAssociateUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateUserResponse],
            error_mapper=associate_user_error_mapper,
            request_options=request_options,
        )

    async def disassociate_user(
        self,
        *,
        body: UserDisassociateUserRequest | UserDisassociateUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateUserResponse, DisassociateUserErrorBody]:
        """Disassociates the user from an EC2 instance providing user-based subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/user/DisassociateUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserDisassociateUserRequest | UserDisassociateUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateUserResponse],
            error_mapper=disassociate_user_error_mapper,
            request_options=request_options,
        )

    async def list_product_subscriptions(
        self,
        *,
        body: UserListProductSubscriptionsRequest | UserListProductSubscriptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProductSubscriptionsResponse, ListProductSubscriptionsErrorBody]:
        """Lists the user-based subscription products available from an identity provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/user/ListProductSubscriptions"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserListProductSubscriptionsRequest | UserListProductSubscriptionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProductSubscriptionsResponse],
            error_mapper=list_product_subscriptions_error_mapper,
            request_options=request_options,
        )

    async def list_user_associations(
        self,
        *,
        body: UserListUserAssociationsRequest | UserListUserAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUserAssociationsResponse, ListUserAssociationsErrorBody]:
        """Lists user associations for an identity provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/user/ListUserAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserListUserAssociationsRequest | UserListUserAssociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListUserAssociationsResponse],
            error_mapper=list_user_associations_error_mapper,
            request_options=request_options,
        )

    async def start_product_subscription(
        self,
        *,
        body: UserStartProductSubscriptionRequest | UserStartProductSubscriptionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartProductSubscriptionResponse, StartProductSubscriptionErrorBody]:
        """Starts a product subscription for a user with the specified identity provider. Your estimated bill for
        charges on the number of users and related costs will take 48 hours to appear for billing periods that haven't
        closed (marked as Pending billing status) in Amazon Web Services Billing. For more information, see Viewing your
        monthly charges in the Amazon Web Services Billing User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/user/StartProductSubscription"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserStartProductSubscriptionRequest | UserStartProductSubscriptionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartProductSubscriptionResponse],
            error_mapper=start_product_subscription_error_mapper,
            request_options=request_options,
        )

    async def stop_product_subscription(
        self,
        *,
        body: UserStopProductSubscriptionRequest | UserStopProductSubscriptionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopProductSubscriptionResponse, StopProductSubscriptionErrorBody]:
        """Stops a product subscription for a user with the specified identity provider.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api(
                "/user/StopProductSubscription"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserStopProductSubscriptionRequest | UserStopProductSubscriptionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopProductSubscriptionResponse],
            error_mapper=stop_product_subscription_error_mapper,
            request_options=request_options,
        )
