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
from ..errors.create_token_error import CreateTokenErrorBody, create_token_error_mapper
from ..errors.delete_token_error import DeleteTokenErrorBody, delete_token_error_mapper
from ..errors.list_tokens_error import ListTokensErrorBody, list_tokens_error_mapper
from ..models.enums.x_amz_target_aws_license_manager_token_api import XAmzTargetAwsLicenseManagerTokenApiOrStr
from ..models.enums.x_amz_target_delete_token import XAmzTargetDeleteTokenOrStr
from ..models.enums.x_amz_target_list_tokens import XAmzTargetListTokensOrStr
from ..server.server import Server


class Token:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TokenWithRawResponse(client, server, auth)

    def create_token(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerTokenApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a long-lived token. A refresh token is a JWT token used to get an access token. With an access token,
        you can call AssumeRoleWithWebIdentity to get role credentials that you can use to call License Manager to
        manage the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException RateLimitExceededException
                ResourceLimitExceededException; ResourceNotFoundException; ValidationException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_token(x_amz_target, request_options=request_options))

    def delete_token(
        self, x_amz_target: XAmzTargetDeleteTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified token. Must be called in the license home Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException RateLimitExceededException ResourceNotFoundException;
                ValidationException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_token(x_amz_target, request_options=request_options))

    def list_tokens(
        self, x_amz_target: XAmzTargetListTokensOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists your tokens.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException RateLimitExceededException ServerInternalException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tokens(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TokenWithRawResponse:
        return self._with_raw_response


class AsyncToken:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTokenWithRawResponse(client, server, auth)

    async def create_token(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerTokenApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a long-lived token. A refresh token is a JWT token used to get an access token. With an access token,
        you can call AssumeRoleWithWebIdentity to get role credentials that you can use to call License Manager to
        manage the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException RateLimitExceededException
                ResourceLimitExceededException; ResourceNotFoundException; ValidationException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_token(x_amz_target, request_options=request_options))

    async def delete_token(
        self, x_amz_target: XAmzTargetDeleteTokenOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified token. Must be called in the license home Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException RateLimitExceededException ResourceNotFoundException;
                ValidationException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_token(x_amz_target, request_options=request_options))

    async def list_tokens(
        self, x_amz_target: XAmzTargetListTokensOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists your tokens.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException RateLimitExceededException ServerInternalException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_tokens(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTokenWithRawResponse:
        return self._with_raw_response


class TokenWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_token(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerTokenApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTokenErrorBody]:
        """Creates a long-lived token. A refresh token is a JWT token used to get an access token. With an access token,
        you can call AssumeRoleWithWebIdentity to get role credentials that you can use to call License Manager to
        manage the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateToken"),
            headers=[
                param[XAmzTargetAwsLicenseManagerTokenApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_token_error_mapper,
            request_options=request_options,
        )

    def delete_token(
        self, x_amz_target: XAmzTargetDeleteTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTokenErrorBody]:
        """Deletes the specified token. Must be called in the license home Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteToken"),
            headers=[
                param[XAmzTargetDeleteTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_token_error_mapper,
            request_options=request_options,
        )

    def list_tokens(
        self, x_amz_target: XAmzTargetListTokensOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTokensErrorBody]:
        """Lists your tokens.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTokens"),
            headers=[
                param[XAmzTargetListTokensOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tokens_error_mapper,
            request_options=request_options,
        )


class AsyncTokenWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_token(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerTokenApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTokenErrorBody]:
        """Creates a long-lived token. A refresh token is a JWT token used to get an access token. With an access token,
        you can call AssumeRoleWithWebIdentity to get role credentials that you can use to call License Manager to
        manage the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateToken"),
            headers=[
                param[XAmzTargetAwsLicenseManagerTokenApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_token_error_mapper,
            request_options=request_options,
        )

    async def delete_token(
        self, x_amz_target: XAmzTargetDeleteTokenOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTokenErrorBody]:
        """Deletes the specified token. Must be called in the license home Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteToken"),
            headers=[
                param[XAmzTargetDeleteTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_token_error_mapper,
            request_options=request_options,
        )

    async def list_tokens(
        self, x_amz_target: XAmzTargetListTokensOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTokensErrorBody]:
        """Lists your tokens.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTokens"),
            headers=[
                param[XAmzTargetListTokensOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tokens_error_mapper,
            request_options=request_options,
        )
