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
from ..errors.create_license_asset_ruleset_error import (
    CreateLicenseAssetRulesetErrorBody,
    create_license_asset_ruleset_error_mapper,
)
from ..errors.delete_license_asset_ruleset_error import (
    DeleteLicenseAssetRulesetErrorBody,
    delete_license_asset_ruleset_error_mapper,
)
from ..errors.get_license_asset_ruleset_error import (
    GetLicenseAssetRulesetErrorBody,
    get_license_asset_ruleset_error_mapper,
)
from ..errors.list_license_asset_rulesets_error import (
    ListLicenseAssetRulesetsErrorBody,
    list_license_asset_rulesets_error_mapper,
)
from ..errors.update_license_asset_ruleset_error import (
    UpdateLicenseAssetRulesetErrorBody,
    update_license_asset_ruleset_error_mapper,
)
from ..models.enums.x_amz_target_aws_license_manager_license_asset_ruleset_api import (
    XAmzTargetAwsLicenseManagerLicenseAssetRulesetApiOrStr,
)
from ..models.enums.x_amz_target_delete_license_asset_ruleset import XAmzTargetDeleteLicenseAssetRulesetOrStr
from ..models.enums.x_amz_target_get_license_asset_ruleset import XAmzTargetGetLicenseAssetRulesetOrStr
from ..models.enums.x_amz_target_list_license_asset_rulesets import XAmzTargetListLicenseAssetRulesetsOrStr
from ..models.enums.x_amz_target_update_license_asset_ruleset import XAmzTargetUpdateLicenseAssetRulesetOrStr
from ..server.server import Server


class LicenseAssetRulesetApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LicenseAssetRulesetApiWithRawResponse(client, server, auth)

    def create_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetRulesetApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a license asset ruleset.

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
            self._with_raw_response.create_license_asset_ruleset(x_amz_target, request_options=request_options)
        )

    def delete_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetDeleteLicenseAssetRulesetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a license asset ruleset.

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
            self._with_raw_response.delete_license_asset_ruleset(x_amz_target, request_options=request_options)
        )

    def get_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetGetLicenseAssetRulesetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a license asset ruleset.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_license_asset_ruleset(x_amz_target, request_options=request_options))

    def list_license_asset_rulesets(
        self,
        x_amz_target: XAmzTargetListLicenseAssetRulesetsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists license asset rulesets.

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
            self._with_raw_response.list_license_asset_rulesets(x_amz_target, request_options=request_options)
        )

    def update_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetUpdateLicenseAssetRulesetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a license asset ruleset.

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
            self._with_raw_response.update_license_asset_ruleset(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LicenseAssetRulesetApiWithRawResponse:
        return self._with_raw_response


class AsyncLicenseAssetRulesetApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLicenseAssetRulesetApiWithRawResponse(client, server, auth)

    async def create_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetRulesetApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a license asset ruleset.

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
            await self._with_raw_response.create_license_asset_ruleset(x_amz_target, request_options=request_options)
        )

    async def delete_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetDeleteLicenseAssetRulesetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a license asset ruleset.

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
            await self._with_raw_response.delete_license_asset_ruleset(x_amz_target, request_options=request_options)
        )

    async def get_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetGetLicenseAssetRulesetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a license asset ruleset.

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
            await self._with_raw_response.get_license_asset_ruleset(x_amz_target, request_options=request_options)
        )

    async def list_license_asset_rulesets(
        self,
        x_amz_target: XAmzTargetListLicenseAssetRulesetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists license asset rulesets.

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
            await self._with_raw_response.list_license_asset_rulesets(x_amz_target, request_options=request_options)
        )

    async def update_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetUpdateLicenseAssetRulesetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a license asset ruleset.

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
            await self._with_raw_response.update_license_asset_ruleset(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLicenseAssetRulesetApiWithRawResponse:
        return self._with_raw_response


class LicenseAssetRulesetApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetRulesetApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLicenseAssetRulesetErrorBody]:
        """Creates a license asset ruleset.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicenseAssetRuleset"),
            headers=[
                param[XAmzTargetAwsLicenseManagerLicenseAssetRulesetApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_license_asset_ruleset_error_mapper,
            request_options=request_options,
        )

    def delete_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetDeleteLicenseAssetRulesetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLicenseAssetRulesetErrorBody]:
        """Deletes a license asset ruleset.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLicenseAssetRuleset"),
            headers=[
                param[XAmzTargetDeleteLicenseAssetRulesetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_license_asset_ruleset_error_mapper,
            request_options=request_options,
        )

    def get_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetGetLicenseAssetRulesetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLicenseAssetRulesetErrorBody]:
        """Gets a license asset ruleset.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicenseAssetRuleset"),
            headers=[
                param[XAmzTargetGetLicenseAssetRulesetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_license_asset_ruleset_error_mapper,
            request_options=request_options,
        )

    def list_license_asset_rulesets(
        self,
        x_amz_target: XAmzTargetListLicenseAssetRulesetsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseAssetRulesetsErrorBody]:
        """Lists license asset rulesets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseAssetRulesets"),
            headers=[
                param[XAmzTargetListLicenseAssetRulesetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_license_asset_rulesets_error_mapper,
            request_options=request_options,
        )

    def update_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetUpdateLicenseAssetRulesetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLicenseAssetRulesetErrorBody]:
        """Updates a license asset ruleset.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLicenseAssetRuleset"),
            headers=[
                param[XAmzTargetUpdateLicenseAssetRulesetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_license_asset_ruleset_error_mapper,
            request_options=request_options,
        )


class AsyncLicenseAssetRulesetApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetRulesetApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLicenseAssetRulesetErrorBody]:
        """Creates a license asset ruleset.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicenseAssetRuleset"),
            headers=[
                param[XAmzTargetAwsLicenseManagerLicenseAssetRulesetApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_license_asset_ruleset_error_mapper,
            request_options=request_options,
        )

    async def delete_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetDeleteLicenseAssetRulesetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLicenseAssetRulesetErrorBody]:
        """Deletes a license asset ruleset.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLicenseAssetRuleset"),
            headers=[
                param[XAmzTargetDeleteLicenseAssetRulesetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_license_asset_ruleset_error_mapper,
            request_options=request_options,
        )

    async def get_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetGetLicenseAssetRulesetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLicenseAssetRulesetErrorBody]:
        """Gets a license asset ruleset.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicenseAssetRuleset"),
            headers=[
                param[XAmzTargetGetLicenseAssetRulesetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_license_asset_ruleset_error_mapper,
            request_options=request_options,
        )

    async def list_license_asset_rulesets(
        self,
        x_amz_target: XAmzTargetListLicenseAssetRulesetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseAssetRulesetsErrorBody]:
        """Lists license asset rulesets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseAssetRulesets"),
            headers=[
                param[XAmzTargetListLicenseAssetRulesetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_license_asset_rulesets_error_mapper,
            request_options=request_options,
        )

    async def update_license_asset_ruleset(
        self,
        x_amz_target: XAmzTargetUpdateLicenseAssetRulesetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLicenseAssetRulesetErrorBody]:
        """Updates a license asset ruleset.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLicenseAssetRuleset"),
            headers=[
                param[XAmzTargetUpdateLicenseAssetRulesetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_license_asset_ruleset_error_mapper,
            request_options=request_options,
        )
