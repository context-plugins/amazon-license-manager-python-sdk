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
from ..errors.create_license_configuration_error import (
    CreateLicenseConfigurationErrorBody,
    create_license_configuration_error_mapper,
)
from ..errors.delete_license_configuration_error import (
    DeleteLicenseConfigurationErrorBody,
    delete_license_configuration_error_mapper,
)
from ..errors.get_license_configuration_error import (
    GetLicenseConfigurationErrorBody,
    get_license_configuration_error_mapper,
)
from ..errors.list_license_configurations_error import (
    ListLicenseConfigurationsErrorBody,
    list_license_configurations_error_mapper,
)
from ..errors.list_license_configurations_for_organization_error import (
    ListLicenseConfigurationsForOrganizationErrorBody,
    list_license_configurations_for_organization_error_mapper,
)
from ..errors.update_license_configuration_error import (
    UpdateLicenseConfigurationErrorBody,
    update_license_configuration_error_mapper,
)
from ..models.enums.x_amz_target_aws_license_manager_license_configurations_api import (
    XAmzTargetAwsLicenseManagerLicenseConfigurationsApiOrStr,
)
from ..models.enums.x_amz_target_delete_license_configuration import XAmzTargetDeleteLicenseConfigurationOrStr
from ..models.enums.x_amz_target_get_license_configuration import XAmzTargetGetLicenseConfigurationOrStr
from ..models.enums.x_amz_target_list_license_configurations import XAmzTargetListLicenseConfigurationsOrStr
from ..models.enums.x_amz_target_list_license_configurations_for_organization import (
    XAmzTargetListLicenseConfigurationsForOrganizationOrStr,
)
from ..models.enums.x_amz_target_update_license_configuration import XAmzTargetUpdateLicenseConfigurationOrStr
from ..server.server import Server


class LicenseConfigurations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LicenseConfigurationsWithRawResponse(client, server, auth)

    def create_license_configuration(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseConfigurationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a license configuration. A license configuration is an abstraction of a customer license agreement
        that can be consumed and enforced by License Manager. Components include specifications for the license type
        (licensing by instance, socket, CPU, or vCPU), allowed tenancy (shared tenancy, Dedicated Instance, Dedicated
        Host, or all of these), license affinity to host (how long a license must be associated with a host), and the
        number of licenses purchased and used.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException RateLimitExceededException ServerInternalException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.create_license_configuration(x_amz_target, request_options=request_options)
        )

    def delete_license_configuration(
        self,
        x_amz_target: XAmzTargetDeleteLicenseConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified license configuration. You cannot delete a license configuration that is in use.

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
            self._with_raw_response.delete_license_configuration(x_amz_target, request_options=request_options)
        )

    def get_license_configuration(
        self,
        x_amz_target: XAmzTargetGetLicenseConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets detailed information about the specified license configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_license_configuration(x_amz_target, request_options=request_options))

    def list_license_configurations(
        self,
        x_amz_target: XAmzTargetListLicenseConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the license configurations for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException FilterLimitExceededException;
                InvalidParameterValueException RateLimitExceededException ServerInternalException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_license_configurations(x_amz_target, request_options=request_options)
        )

    def list_license_configurations_for_organization(
        self,
        x_amz_target: XAmzTargetListLicenseConfigurationsForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists license configurations for an organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException FilterLimitExceededException;
                InvalidParameterValueException RateLimitExceededException ServerInternalException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_license_configurations_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    def update_license_configuration(
        self,
        x_amz_target: XAmzTargetUpdateLicenseConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the attributes of an existing license configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException ConflictException InvalidParameterValueException;
                ResourceLimitExceededException RateLimitExceededException ServerInternalException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.update_license_configuration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LicenseConfigurationsWithRawResponse:
        return self._with_raw_response


class AsyncLicenseConfigurations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLicenseConfigurationsWithRawResponse(client, server, auth)

    async def create_license_configuration(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseConfigurationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a license configuration. A license configuration is an abstraction of a customer license agreement
        that can be consumed and enforced by License Manager. Components include specifications for the license type
        (licensing by instance, socket, CPU, or vCPU), allowed tenancy (shared tenancy, Dedicated Instance, Dedicated
        Host, or all of these), license affinity to host (how long a license must be associated with a host), and the
        number of licenses purchased and used.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceLimitExceededException RateLimitExceededException ServerInternalException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_license_configuration(x_amz_target, request_options=request_options)
        )

    async def delete_license_configuration(
        self,
        x_amz_target: XAmzTargetDeleteLicenseConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified license configuration. You cannot delete a license configuration that is in use.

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
            await self._with_raw_response.delete_license_configuration(x_amz_target, request_options=request_options)
        )

    async def get_license_configuration(
        self,
        x_amz_target: XAmzTargetGetLicenseConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets detailed information about the specified license configuration.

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
            await self._with_raw_response.get_license_configuration(x_amz_target, request_options=request_options)
        )

    async def list_license_configurations(
        self,
        x_amz_target: XAmzTargetListLicenseConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the license configurations for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException FilterLimitExceededException;
                InvalidParameterValueException RateLimitExceededException ServerInternalException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_license_configurations(x_amz_target, request_options=request_options)
        )

    async def list_license_configurations_for_organization(
        self,
        x_amz_target: XAmzTargetListLicenseConfigurationsForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists license configurations for an organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException FilterLimitExceededException;
                InvalidParameterValueException RateLimitExceededException ServerInternalException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_license_configurations_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_license_configuration(
        self,
        x_amz_target: XAmzTargetUpdateLicenseConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the attributes of an existing license configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException ConflictException InvalidParameterValueException;
                ResourceLimitExceededException RateLimitExceededException ServerInternalException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_license_configuration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLicenseConfigurationsWithRawResponse:
        return self._with_raw_response


class LicenseConfigurationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_license_configuration(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseConfigurationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLicenseConfigurationErrorBody]:
        """Creates a license configuration. A license configuration is an abstraction of a customer license agreement
        that can be consumed and enforced by License Manager. Components include specifications for the license type
        (licensing by instance, socket, CPU, or vCPU), allowed tenancy (shared tenancy, Dedicated Instance, Dedicated
        Host, or all of these), license affinity to host (how long a license must be associated with a host), and the
        number of licenses purchased and used.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicenseConfiguration"),
            headers=[
                param[XAmzTargetAwsLicenseManagerLicenseConfigurationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_license_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_license_configuration(
        self,
        x_amz_target: XAmzTargetDeleteLicenseConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLicenseConfigurationErrorBody]:
        """Deletes the specified license configuration. You cannot delete a license configuration that is in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLicenseConfiguration"),
            headers=[
                param[XAmzTargetDeleteLicenseConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_license_configuration_error_mapper,
            request_options=request_options,
        )

    def get_license_configuration(
        self,
        x_amz_target: XAmzTargetGetLicenseConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLicenseConfigurationErrorBody]:
        """Gets detailed information about the specified license configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicenseConfiguration"),
            headers=[
                param[XAmzTargetGetLicenseConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_license_configuration_error_mapper,
            request_options=request_options,
        )

    def list_license_configurations(
        self,
        x_amz_target: XAmzTargetListLicenseConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseConfigurationsErrorBody]:
        """Lists the license configurations for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseConfigurations"),
            headers=[
                param[XAmzTargetListLicenseConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_license_configurations_error_mapper,
            request_options=request_options,
        )

    def list_license_configurations_for_organization(
        self,
        x_amz_target: XAmzTargetListLicenseConfigurationsForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseConfigurationsForOrganizationErrorBody]:
        """Lists license configurations for an organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseConfigurationsForOrganization"),
            headers=[
                param[XAmzTargetListLicenseConfigurationsForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_license_configurations_for_organization_error_mapper,
            request_options=request_options,
        )

    def update_license_configuration(
        self,
        x_amz_target: XAmzTargetUpdateLicenseConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLicenseConfigurationErrorBody]:
        """Modifies the attributes of an existing license configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLicenseConfiguration"),
            headers=[
                param[XAmzTargetUpdateLicenseConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_license_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncLicenseConfigurationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_license_configuration(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerLicenseConfigurationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLicenseConfigurationErrorBody]:
        """Creates a license configuration. A license configuration is an abstraction of a customer license agreement
        that can be consumed and enforced by License Manager. Components include specifications for the license type
        (licensing by instance, socket, CPU, or vCPU), allowed tenancy (shared tenancy, Dedicated Instance, Dedicated
        Host, or all of these), license affinity to host (how long a license must be associated with a host), and the
        number of licenses purchased and used.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicenseConfiguration"),
            headers=[
                param[XAmzTargetAwsLicenseManagerLicenseConfigurationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_license_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_license_configuration(
        self,
        x_amz_target: XAmzTargetDeleteLicenseConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLicenseConfigurationErrorBody]:
        """Deletes the specified license configuration. You cannot delete a license configuration that is in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLicenseConfiguration"),
            headers=[
                param[XAmzTargetDeleteLicenseConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_license_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_license_configuration(
        self,
        x_amz_target: XAmzTargetGetLicenseConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLicenseConfigurationErrorBody]:
        """Gets detailed information about the specified license configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicenseConfiguration"),
            headers=[
                param[XAmzTargetGetLicenseConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_license_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_license_configurations(
        self,
        x_amz_target: XAmzTargetListLicenseConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseConfigurationsErrorBody]:
        """Lists the license configurations for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseConfigurations"),
            headers=[
                param[XAmzTargetListLicenseConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_license_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_license_configurations_for_organization(
        self,
        x_amz_target: XAmzTargetListLicenseConfigurationsForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseConfigurationsForOrganizationErrorBody]:
        """Lists license configurations for an organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseConfigurationsForOrganization"),
            headers=[
                param[XAmzTargetListLicenseConfigurationsForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_license_configurations_for_organization_error_mapper,
            request_options=request_options,
        )

    async def update_license_configuration(
        self,
        x_amz_target: XAmzTargetUpdateLicenseConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLicenseConfigurationErrorBody]:
        """Modifies the attributes of an existing license configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLicenseConfiguration"),
            headers=[
                param[XAmzTargetUpdateLicenseConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_license_configuration_error_mapper,
            request_options=request_options,
        )
