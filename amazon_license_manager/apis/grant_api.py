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
from ..errors.accept_grant_error import AcceptGrantErrorBody, accept_grant_error_mapper
from ..errors.create_grant_error import CreateGrantErrorBody, create_grant_error_mapper
from ..errors.delete_grant_error import DeleteGrantErrorBody, delete_grant_error_mapper
from ..errors.get_grant_error import GetGrantErrorBody, get_grant_error_mapper
from ..errors.reject_grant_error import RejectGrantErrorBody, reject_grant_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_create_grant import XAmzTargetCreateGrantOrStr
from ..models.enums.x_amz_target_delete_grant import XAmzTargetDeleteGrantOrStr
from ..models.enums.x_amz_target_get_grant import XAmzTargetGetGrantOrStr
from ..models.enums.x_amz_target_reject_grant import XAmzTargetRejectGrantOrStr
from ..server.server import Server


class GrantApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GrantApiWithRawResponse(client, server, auth)

    def accept_grant(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Accepts the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.accept_grant(x_amz_target, request_options=request_options))

    def create_grant(
        self, x_amz_target: XAmzTargetCreateGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a grant for the specified license. A grant shares the use of license entitlements with a specific
        Amazon Web Services account, an organization, or an organizational unit (OU). For more information, see Granted
        licenses in License Manager in the License Manager User Guide. Set the type of grant with the GrantType field:
        BuyerGrant - The default grant type, created by the seller when a customer subscribes to a product. The seller
        creates a license for the subscription and a buyer grant for the customer. With a buyer grant, the customer can
        use, consume, and distribute the license, according to the permissions the seller sets in the product contract.
        DelegateGrant - A delegate grant gives the grantee read-only visibility into the licenses and grants that you
        have distributed to buyers for a product. The grantee can monitor that activity on your behalf, and can also
        listen for the related Amazon EventBridge events. A delegate grant conveys no entitlement to use the licenses,
        and its only allowed operation is ListReceivedLicenses. You must create the delegate grant, and its license,
        from the same Amazon Web Services account that you used to create those buyer licenses and grants

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_grant(x_amz_target, request_options=request_options))

    def delete_grant(
        self, x_amz_target: XAmzTargetDeleteGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_grant(x_amz_target, request_options=request_options))

    def get_grant(
        self, x_amz_target: XAmzTargetGetGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets detailed information about the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_grant(x_amz_target, request_options=request_options))

    def reject_grant(
        self, x_amz_target: XAmzTargetRejectGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Rejects the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reject_grant(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> GrantApiWithRawResponse:
        return self._with_raw_response


class AsyncGrantApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGrantApiWithRawResponse(client, server, auth)

    async def accept_grant(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Accepts the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.accept_grant(x_amz_target, request_options=request_options))

    async def create_grant(
        self, x_amz_target: XAmzTargetCreateGrantOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a grant for the specified license. A grant shares the use of license entitlements with a specific
        Amazon Web Services account, an organization, or an organizational unit (OU). For more information, see Granted
        licenses in License Manager in the License Manager User Guide. Set the type of grant with the GrantType field:
        BuyerGrant - The default grant type, created by the seller when a customer subscribes to a product. The seller
        creates a license for the subscription and a buyer grant for the customer. With a buyer grant, the customer can
        use, consume, and distribute the license, according to the permissions the seller sets in the product contract.
        DelegateGrant - A delegate grant gives the grantee read-only visibility into the licenses and grants that you
        have distributed to buyers for a product. The grantee can monitor that activity on your behalf, and can also
        listen for the related Amazon EventBridge events. A delegate grant conveys no entitlement to use the licenses,
        and its only allowed operation is ListReceivedLicenses. You must create the delegate grant, and its license,
        from the same Amazon Web Services account that you used to create those buyer licenses and grants

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_grant(x_amz_target, request_options=request_options))

    async def delete_grant(
        self, x_amz_target: XAmzTargetDeleteGrantOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_grant(x_amz_target, request_options=request_options))

    async def get_grant(
        self, x_amz_target: XAmzTargetGetGrantOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets detailed information about the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_grant(x_amz_target, request_options=request_options))

    async def reject_grant(
        self, x_amz_target: XAmzTargetRejectGrantOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Rejects the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reject_grant(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGrantApiWithRawResponse:
        return self._with_raw_response


class GrantApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_grant(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AcceptGrantErrorBody]:
        """Accepts the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AcceptGrant"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=accept_grant_error_mapper,
            request_options=request_options,
        )

    def create_grant(
        self, x_amz_target: XAmzTargetCreateGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateGrantErrorBody]:
        """Creates a grant for the specified license. A grant shares the use of license entitlements with a specific
        Amazon Web Services account, an organization, or an organizational unit (OU). For more information, see Granted
        licenses in License Manager in the License Manager User Guide. Set the type of grant with the GrantType field:
        BuyerGrant - The default grant type, created by the seller when a customer subscribes to a product. The seller
        creates a license for the subscription and a buyer grant for the customer. With a buyer grant, the customer can
        use, consume, and distribute the license, according to the permissions the seller sets in the product contract.
        DelegateGrant - A delegate grant gives the grantee read-only visibility into the licenses and grants that you
        have distributed to buyers for a product. The grantee can monitor that activity on your behalf, and can also
        listen for the related Amazon EventBridge events. A delegate grant conveys no entitlement to use the licenses,
        and its only allowed operation is ListReceivedLicenses. You must create the delegate grant, and its license,
        from the same Amazon Web Services account that you used to create those buyer licenses and grants

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateGrant"),
            headers=[
                param[XAmzTargetCreateGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_grant_error_mapper,
            request_options=request_options,
        )

    def delete_grant(
        self, x_amz_target: XAmzTargetDeleteGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteGrantErrorBody]:
        """Deletes the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteGrant"),
            headers=[
                param[XAmzTargetDeleteGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_grant_error_mapper,
            request_options=request_options,
        )

    def get_grant(
        self, x_amz_target: XAmzTargetGetGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetGrantErrorBody]:
        """Gets detailed information about the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetGrant"),
            headers=[
                param[XAmzTargetGetGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_grant_error_mapper,
            request_options=request_options,
        )

    def reject_grant(
        self, x_amz_target: XAmzTargetRejectGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RejectGrantErrorBody]:
        """Rejects the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RejectGrant"),
            headers=[
                param[XAmzTargetRejectGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reject_grant_error_mapper,
            request_options=request_options,
        )


class AsyncGrantApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_grant(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AcceptGrantErrorBody]:
        """Accepts the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AcceptGrant"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=accept_grant_error_mapper,
            request_options=request_options,
        )

    async def create_grant(
        self, x_amz_target: XAmzTargetCreateGrantOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateGrantErrorBody]:
        """Creates a grant for the specified license. A grant shares the use of license entitlements with a specific
        Amazon Web Services account, an organization, or an organizational unit (OU). For more information, see Granted
        licenses in License Manager in the License Manager User Guide. Set the type of grant with the GrantType field:
        BuyerGrant - The default grant type, created by the seller when a customer subscribes to a product. The seller
        creates a license for the subscription and a buyer grant for the customer. With a buyer grant, the customer can
        use, consume, and distribute the license, according to the permissions the seller sets in the product contract.
        DelegateGrant - A delegate grant gives the grantee read-only visibility into the licenses and grants that you
        have distributed to buyers for a product. The grantee can monitor that activity on your behalf, and can also
        listen for the related Amazon EventBridge events. A delegate grant conveys no entitlement to use the licenses,
        and its only allowed operation is ListReceivedLicenses. You must create the delegate grant, and its license,
        from the same Amazon Web Services account that you used to create those buyer licenses and grants

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateGrant"),
            headers=[
                param[XAmzTargetCreateGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_grant_error_mapper,
            request_options=request_options,
        )

    async def delete_grant(
        self, x_amz_target: XAmzTargetDeleteGrantOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteGrantErrorBody]:
        """Deletes the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteGrant"),
            headers=[
                param[XAmzTargetDeleteGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_grant_error_mapper,
            request_options=request_options,
        )

    async def get_grant(
        self, x_amz_target: XAmzTargetGetGrantOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetGrantErrorBody]:
        """Gets detailed information about the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetGrant"),
            headers=[
                param[XAmzTargetGetGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_grant_error_mapper,
            request_options=request_options,
        )

    async def reject_grant(
        self, x_amz_target: XAmzTargetRejectGrantOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RejectGrantErrorBody]:
        """Rejects the specified grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RejectGrant"),
            headers=[
                param[XAmzTargetRejectGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reject_grant_error_mapper,
            request_options=request_options,
        )
