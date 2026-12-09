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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.check_in_license_error import CheckInLicenseErrorBody, check_in_license_error_mapper
from ..errors.checkout_borrow_license_error import CheckoutBorrowLicenseErrorBody, checkout_borrow_license_error_mapper
from ..errors.checkout_license_error import CheckoutLicenseErrorBody, checkout_license_error_mapper
from ..errors.create_grant_version_error import CreateGrantVersionErrorBody, create_grant_version_error_mapper
from ..errors.create_license_version_error import CreateLicenseVersionErrorBody, create_license_version_error_mapper
from ..errors.extend_license_consumption_error import (
    ExtendLicenseConsumptionErrorBody,
    extend_license_consumption_error_mapper,
)
from ..errors.get_access_token_error import GetAccessTokenErrorBody, get_access_token_error_mapper
from ..errors.get_license_usage_error import GetLicenseUsageErrorBody, get_license_usage_error_mapper
from ..errors.get_service_settings_aws_license_manager_operations_api_error import (
    GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody,
    get_service_settings_aws_license_manager_operations_api_error_mapper,
)
from ..errors.get_service_settings_error import GetServiceSettingsErrorBody, get_service_settings_error_mapper
from ..errors.list_assets_for_license_asset_group_error import (
    ListAssetsForLicenseAssetGroupErrorBody,
    list_assets_for_license_asset_group_error_mapper,
)
from ..errors.list_associations_for_license_configuration_error import (
    ListAssociationsForLicenseConfigurationErrorBody,
    list_associations_for_license_configuration_error_mapper,
)
from ..errors.list_distributed_grants_error import ListDistributedGrantsErrorBody, list_distributed_grants_error_mapper
from ..errors.list_failures_for_license_configuration_operations_error import (
    ListFailuresForLicenseConfigurationOperationsErrorBody,
    list_failures_for_license_configuration_operations_error_mapper,
)
from ..errors.list_instances_error import ListInstancesErrorBody, list_instances_error_mapper
from ..errors.list_license_specifications_for_resource_error import (
    ListLicenseSpecificationsForResourceErrorBody,
    list_license_specifications_for_resource_error_mapper,
)
from ..errors.list_license_versions_error import ListLicenseVersionsErrorBody, list_license_versions_error_mapper
from ..errors.list_received_grants_error import ListReceivedGrantsErrorBody, list_received_grants_error_mapper
from ..errors.list_received_grants_for_organization_error import (
    ListReceivedGrantsForOrganizationErrorBody,
    list_received_grants_for_organization_error_mapper,
)
from ..errors.list_received_licenses_error import ListReceivedLicensesErrorBody, list_received_licenses_error_mapper
from ..errors.list_received_licenses_for_organization_error import (
    ListReceivedLicensesForOrganizationErrorBody,
    list_received_licenses_for_organization_error_mapper,
)
from ..errors.list_resource_inventory_error import ListResourceInventoryErrorBody, list_resource_inventory_error_mapper
from ..errors.list_tags_for_resource1_error import ListTagsForResource1ErrorBody, list_tags_for_resource1_error_mapper
from ..errors.list_tags_for_resource_aws_license_manager_operations_api_error import (
    ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody,
    list_tags_for_resource_aws_license_manager_operations_api_error_mapper,
)
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.list_usage_for_license_configuration_error import (
    ListUsageForLicenseConfigurationErrorBody,
    list_usage_for_license_configuration_error_mapper,
)
from ..errors.tag_resource1_error import TagResource1ErrorBody, tag_resource1_error_mapper
from ..errors.tag_resource_aws_license_manager_operations_api_error import (
    TagResourceAwsLicenseManagerOperationsApiErrorBody,
    tag_resource_aws_license_manager_operations_api_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource1_error import UntagResource1ErrorBody, untag_resource1_error_mapper
from ..errors.untag_resource_aws_license_manager_operations_api_error import (
    UntagResourceAwsLicenseManagerOperationsApiErrorBody,
    untag_resource_aws_license_manager_operations_api_error_mapper,
)
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_license_specifications_for_resource_error import (
    UpdateLicenseSpecificationsForResourceErrorBody,
    update_license_specifications_for_resource_error_mapper,
)
from ..errors.update_service_settings_aws_license_manager_operations_api_error import (
    UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody,
    update_service_settings_aws_license_manager_operations_api_error_mapper,
)
from ..errors.update_service_settings_error import UpdateServiceSettingsErrorBody, update_service_settings_error_mapper
from ..models.enums.x_amz_target_aws_license_manager_operations_api import XAmzTargetAwsLicenseManagerOperationsApiOrStr
from ..models.enums.x_amz_target_checkout_borrow_license import XAmzTargetCheckoutBorrowLicenseOrStr
from ..models.enums.x_amz_target_checkout_license import XAmzTargetCheckoutLicenseOrStr
from ..models.enums.x_amz_target_create_grant_version import XAmzTargetCreateGrantVersionOrStr
from ..models.enums.x_amz_target_create_license_version import XAmzTargetCreateLicenseVersionOrStr
from ..models.enums.x_amz_target_extend_license_consumption import XAmzTargetExtendLicenseConsumptionOrStr
from ..models.enums.x_amz_target_get_access_token import XAmzTargetGetAccessTokenOrStr
from ..models.enums.x_amz_target_get_license_usage import XAmzTargetGetLicenseUsageOrStr
from ..models.enums.x_amz_target_get_service_settings import XAmzTargetGetServiceSettingsOrStr
from ..models.enums.x_amz_target_list_assets_for_license_asset_group import (
    XAmzTargetListAssetsForLicenseAssetGroupOrStr,
)
from ..models.enums.x_amz_target_list_associations_for_license_configuration import (
    XAmzTargetListAssociationsForLicenseConfigurationOrStr,
)
from ..models.enums.x_amz_target_list_distributed_grants import XAmzTargetListDistributedGrantsOrStr
from ..models.enums.x_amz_target_list_failures_for_license_configuration_operations import (
    XAmzTargetListFailuresForLicenseConfigurationOperationsOrStr,
)
from ..models.enums.x_amz_target_list_license_specifications_for_resource import (
    XAmzTargetListLicenseSpecificationsForResourceOrStr,
)
from ..models.enums.x_amz_target_list_license_versions import XAmzTargetListLicenseVersionsOrStr
from ..models.enums.x_amz_target_list_received_grants import XAmzTargetListReceivedGrantsOrStr
from ..models.enums.x_amz_target_list_received_grants_for_organization import (
    XAmzTargetListReceivedGrantsForOrganizationOrStr,
)
from ..models.enums.x_amz_target_list_received_licenses import XAmzTargetListReceivedLicensesOrStr
from ..models.enums.x_amz_target_list_received_licenses_for_organization import (
    XAmzTargetListReceivedLicensesForOrganizationOrStr,
)
from ..models.enums.x_amz_target_list_resource_inventory import XAmzTargetListResourceInventoryOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_list_usage_for_license_configuration import (
    XAmzTargetListUsageForLicenseConfigurationOrStr,
)
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_license_specifications_for_resource import (
    XAmzTargetUpdateLicenseSpecificationsForResourceOrStr,
)
from ..models.enums.x_amz_target_update_service_settings import XAmzTargetUpdateServiceSettingsOrStr
from ..models.instance_list_instances_request import InstanceListInstancesRequest, InstanceListInstancesRequestDict
from ..models.license_manager_linux_subscriptions_get_service_settings_response import (
    LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse,
)
from ..models.license_manager_linux_subscriptions_list_tags_for_resource_response import (
    LicenseManagerLinuxSubscriptionsListTagsForResourceResponse,
)
from ..models.license_manager_linux_subscriptions_update_service_settings_response import (
    LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse,
)
from ..models.license_manager_user_subscriptions_list_tags_for_resource_response import (
    LicenseManagerUserSubscriptionsListTagsForResourceResponse,
)
from ..models.list_instances_response import ListInstancesResponse
from ..models.subscription_update_service_settings_request import (
    SubscriptionUpdateServiceSettingsRequest,
    SubscriptionUpdateServiceSettingsRequestDict,
)
from ..models.tags_request import TagsRequest, TagsRequestDict
from ..models.tags_request_tag_resource import TagsRequestTagResource, TagsRequestTagResourceDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def check_in_license(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Checks in the specified license. Check in a license when it is no longer in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException ConflictException InvalidParameterValueException;
                ResourceNotFoundException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.check_in_license(x_amz_target, request_options=request_options))

    def checkout_borrow_license(
        self, x_amz_target: XAmzTargetCheckoutBorrowLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Checks out the specified license for offline use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException EntitlementNotAllowedException;
                InvalidParameterValueException; NoEntitlementsAllowedException; ResourceNotFoundException;
                UnsupportedDigitalSignatureMethodException; ValidationException RateLimitExceededException
                ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.checkout_borrow_license(x_amz_target, request_options=request_options))

    def checkout_license(
        self, x_amz_target: XAmzTargetCheckoutLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Checks out the specified license. If the account that created the license is the same that is performing the
        check out, you must specify the account as the beneficiary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                NoEntitlementsAllowedException; ResourceNotFoundException; UnsupportedDigitalSignatureMethodException;
                ValidationException RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.checkout_license(x_amz_target, request_options=request_options))

    def create_grant_version(
        self, x_amz_target: XAmzTargetCreateGrantVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new version of the specified grant. For more information, see Granted licenses in License Manager
        in the License Manager User Guide.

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
        return unwrap(self._with_raw_response.create_grant_version(x_amz_target, request_options=request_options))

    def create_license_version(
        self, x_amz_target: XAmzTargetCreateLicenseVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new version of the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException ConflictException RateLimitExceededException
                ResourceNotFoundException; ValidationException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_license_version(x_amz_target, request_options=request_options))

    def extend_license_consumption(
        self,
        x_amz_target: XAmzTargetExtendLicenseConsumptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Extends the expiration date for license consumption.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceNotFoundException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.extend_license_consumption(x_amz_target, request_options=request_options))

    def get_access_token(
        self, x_amz_target: XAmzTargetGetAccessTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a temporary access token to use with AssumeRoleWithWebIdentity. Access tokens are valid for one hour.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException RateLimitExceededException ServerInternalException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_access_token(x_amz_target, request_options=request_options))

    def get_license_usage(
        self, x_amz_target: XAmzTargetGetLicenseUsageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets detailed information about the usage of the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_license_usage(x_amz_target, request_options=request_options))

    def get_service_settings(
        self, x_amz_target: XAmzTargetGetServiceSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets the License Manager settings for the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_service_settings(x_amz_target, request_options=request_options))

    def get_service_settings_aws_license_manager_operations_api(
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
        return unwrap(
            self._with_raw_response.get_service_settings_aws_license_manager_operations_api(
                request_options=request_options
            ),
        )

    def list_assets_for_license_asset_group(
        self,
        x_amz_target: XAmzTargetListAssetsForLicenseAssetGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists assets for a license asset group.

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
            self._with_raw_response.list_assets_for_license_asset_group(x_amz_target, request_options=request_options)
        )

    def list_associations_for_license_configuration(
        self,
        x_amz_target: XAmzTargetListAssociationsForLicenseConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the resource associations for the specified license configuration. Resource associations need not
        consume licenses from a license configuration. For example, an AMI or a stopped instance might not consume a
        license (depending on the license rules).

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
            self._with_raw_response.list_associations_for_license_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    def list_distributed_grants(
        self, x_amz_target: XAmzTargetListDistributedGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the grants distributed for the specified license.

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
        return unwrap(self._with_raw_response.list_distributed_grants(x_amz_target, request_options=request_options))

    def list_failures_for_license_configuration_operations(
        self,
        x_amz_target: XAmzTargetListFailuresForLicenseConfigurationOperationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the license configuration operations that failed.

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
            self._with_raw_response.list_failures_for_license_configuration_operations(
                x_amz_target, request_options=request_options
            ),
        )

    def list_instances(
        self,
        *,
        body: InstanceListInstancesRequest | InstanceListInstancesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInstancesResponse:
        """Lists the EC2 instances providing user-based subscriptions.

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
        return unwrap(self._with_raw_response.list_instances(body=body, request_options=request_options))

    def list_license_specifications_for_resource(
        self,
        x_amz_target: XAmzTargetListLicenseSpecificationsForResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the license configurations for the specified resource.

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
            self._with_raw_response.list_license_specifications_for_resource(
                x_amz_target, request_options=request_options
            ),
        )

    def list_license_versions(
        self, x_amz_target: XAmzTargetListLicenseVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all versions of the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_license_versions(x_amz_target, request_options=request_options))

    def list_received_grants(
        self, x_amz_target: XAmzTargetListReceivedGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists grants that are received. Received grants are grants created while specifying the recipient as this
        Amazon Web Services account, your organization, or an organizational unit (OU) to which this member account
        belongs.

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
        return unwrap(self._with_raw_response.list_received_grants(x_amz_target, request_options=request_options))

    def list_received_grants_for_organization(
        self,
        x_amz_target: XAmzTargetListReceivedGrantsForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the grants received for all accounts in the organization.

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
        return unwrap(
            self._with_raw_response.list_received_grants_for_organization(x_amz_target, request_options=request_options)
        )

    def list_received_licenses(
        self, x_amz_target: XAmzTargetListReceivedLicensesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists received licenses.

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
        return unwrap(self._with_raw_response.list_received_licenses(x_amz_target, request_options=request_options))

    def list_received_licenses_for_organization(
        self,
        x_amz_target: XAmzTargetListReceivedLicensesForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the licenses received for all accounts in the organization.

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
        return unwrap(
            self._with_raw_response.list_received_licenses_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    def list_resource_inventory(
        self, x_amz_target: XAmzTargetListResourceInventoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists resources managed using Systems Manager inventory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException FailedDependencyException
                FilterLimitExceededException; InvalidParameterValueException RateLimitExceededException
                ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_resource_inventory(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the tags for the specified resource. For more information about tagging support in License Manager, see
        the TagResource operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def list_tags_for_resource1(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> LicenseManagerUserSubscriptionsListTagsForResourceResponse:
        """Returns the list of tags for the specified resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource whose tags you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``LicenseManagerUserSubscriptionsValidationException |
                LicenseManagerUserSubscriptionsResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource1(resource_arn, request_options=request_options))

    def list_tags_for_resource_aws_license_manager_operations_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> LicenseManagerLinuxSubscriptionsListTagsForResourceResponse:
        """List the metadata tags that are assigned to the specified Amazon Web Services resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource for which to list metadata tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``LicenseManagerLinuxSubscriptionsResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_tags_for_resource_aws_license_manager_operations_api(
                resource_arn, request_options=request_options
            ),
        )

    def list_usage_for_license_configuration(
        self,
        x_amz_target: XAmzTargetListUsageForLicenseConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all license usage records for a license configuration, displaying license consumption details by
        resource at a selected point in time. Use this action to audit the current license consumption for any license
        inventory and configuration.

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
            self._with_raw_response.list_usage_for_license_configuration(x_amz_target, request_options=request_options)
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds the specified tags to the specified resource. The following resources support tagging in License
        Manager: Licenses Grants License configurations Report generators

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def tag_resource1(
        self,
        resource_arn: str,
        *,
        body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds tags to a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``LicenseManagerUserSubscriptionsValidationException |
                LicenseManagerUserSubscriptionsResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource1(resource_arn, body=body, request_options=request_options))

    def tag_resource_aws_license_manager_operations_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add metadata tags to the specified Amazon Web Services resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the Amazon Web Services resource to which to add the
                specified metadata tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``LicenseManagerLinuxSubscriptionsResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.tag_resource_aws_license_manager_operations_api(
                resource_arn, body=body, request_options=request_options
            ),
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes the specified tags from the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def untag_resource1(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to remove tags from.
            tag_keys: The tag keys to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ``error`` is
                ``LicenseManagerUserSubscriptionsResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource1(resource_arn, tag_keys, request_options=request_options))

    def untag_resource_aws_license_manager_operations_api(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Remove one or more metadata tag from the specified Amazon Web Services resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the Amazon Web Services resource to remove the metadata tags
                from.
            tag_keys: A list of metadata tag keys to remove from the requested resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ``error`` is
                ``LicenseManagerLinuxSubscriptionsResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.untag_resource_aws_license_manager_operations_api(
                resource_arn, tag_keys, request_options=request_options
            ),
        )

    def update_license_specifications_for_resource(
        self,
        x_amz_target: XAmzTargetUpdateLicenseSpecificationsForResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or removes the specified license configurations for the specified Amazon Web Services resource. You can
        update the license specifications of AMIs, instances, and hosts. You cannot update the license specifications
        for launch templates and CloudFormation templates, as they send license configurations to the operation that
        creates the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException ConflictException InvalidParameterValueException;
                InvalidResourceStateException LicenseUsageException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_license_specifications_for_resource(
                x_amz_target, request_options=request_options
            ),
        )

    def update_service_settings(
        self, x_amz_target: XAmzTargetUpdateServiceSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates License Manager settings for the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException ConflictException InvalidParameterValueException;
                ValidationException RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_service_settings(x_amz_target, request_options=request_options))

    def update_service_settings_aws_license_manager_operations_api(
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
        return unwrap(
            self._with_raw_response.update_service_settings_aws_license_manager_operations_api(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def check_in_license(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Checks in the specified license. Check in a license when it is no longer in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException ConflictException InvalidParameterValueException;
                ResourceNotFoundException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.check_in_license(x_amz_target, request_options=request_options))

    async def checkout_borrow_license(
        self,
        x_amz_target: XAmzTargetCheckoutBorrowLicenseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Checks out the specified license for offline use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException EntitlementNotAllowedException;
                InvalidParameterValueException; NoEntitlementsAllowedException; ResourceNotFoundException;
                UnsupportedDigitalSignatureMethodException; ValidationException RateLimitExceededException
                ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.checkout_borrow_license(x_amz_target, request_options=request_options)
        )

    async def checkout_license(
        self, x_amz_target: XAmzTargetCheckoutLicenseOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Checks out the specified license. If the account that created the license is the same that is performing the
        check out, you must specify the account as the beneficiary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                NoEntitlementsAllowedException; ResourceNotFoundException; UnsupportedDigitalSignatureMethodException;
                ValidationException RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.checkout_license(x_amz_target, request_options=request_options))

    async def create_grant_version(
        self,
        x_amz_target: XAmzTargetCreateGrantVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new version of the specified grant. For more information, see Granted licenses in License Manager
        in the License Manager User Guide.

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
        return unwrap(await self._with_raw_response.create_grant_version(x_amz_target, request_options=request_options))

    async def create_license_version(
        self,
        x_amz_target: XAmzTargetCreateLicenseVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new version of the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException ConflictException RateLimitExceededException
                ResourceNotFoundException; ValidationException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_license_version(x_amz_target, request_options=request_options)
        )

    async def extend_license_consumption(
        self,
        x_amz_target: XAmzTargetExtendLicenseConsumptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Extends the expiration date for license consumption.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException;
                ResourceNotFoundException; ValidationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.extend_license_consumption(x_amz_target, request_options=request_options)
        )

    async def get_access_token(
        self, x_amz_target: XAmzTargetGetAccessTokenOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets a temporary access token to use with AssumeRoleWithWebIdentity. Access tokens are valid for one hour.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException RateLimitExceededException ServerInternalException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_access_token(x_amz_target, request_options=request_options))

    async def get_license_usage(
        self, x_amz_target: XAmzTargetGetLicenseUsageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets detailed information about the usage of the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_license_usage(x_amz_target, request_options=request_options))

    async def get_service_settings(
        self,
        x_amz_target: XAmzTargetGetServiceSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the License Manager settings for the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_service_settings(x_amz_target, request_options=request_options))

    async def get_service_settings_aws_license_manager_operations_api(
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
        return unwrap(
            await self._with_raw_response.get_service_settings_aws_license_manager_operations_api(
                request_options=request_options
            ),
        )

    async def list_assets_for_license_asset_group(
        self,
        x_amz_target: XAmzTargetListAssetsForLicenseAssetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists assets for a license asset group.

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
            await self._with_raw_response.list_assets_for_license_asset_group(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_associations_for_license_configuration(
        self,
        x_amz_target: XAmzTargetListAssociationsForLicenseConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the resource associations for the specified license configuration. Resource associations need not
        consume licenses from a license configuration. For example, an AMI or a stopped instance might not consume a
        license (depending on the license rules).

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
            await self._with_raw_response.list_associations_for_license_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_distributed_grants(
        self,
        x_amz_target: XAmzTargetListDistributedGrantsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the grants distributed for the specified license.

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
        return unwrap(
            await self._with_raw_response.list_distributed_grants(x_amz_target, request_options=request_options)
        )

    async def list_failures_for_license_configuration_operations(
        self,
        x_amz_target: XAmzTargetListFailuresForLicenseConfigurationOperationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the license configuration operations that failed.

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
            await self._with_raw_response.list_failures_for_license_configuration_operations(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_instances(
        self,
        *,
        body: InstanceListInstancesRequest | InstanceListInstancesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInstancesResponse:
        """Lists the EC2 instances providing user-based subscriptions.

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
        return unwrap(await self._with_raw_response.list_instances(body=body, request_options=request_options))

    async def list_license_specifications_for_resource(
        self,
        x_amz_target: XAmzTargetListLicenseSpecificationsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the license configurations for the specified resource.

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
            await self._with_raw_response.list_license_specifications_for_resource(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_license_versions(
        self,
        x_amz_target: XAmzTargetListLicenseVersionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all versions of the specified license.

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
            await self._with_raw_response.list_license_versions(x_amz_target, request_options=request_options)
        )

    async def list_received_grants(
        self,
        x_amz_target: XAmzTargetListReceivedGrantsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists grants that are received. Received grants are grants created while specifying the recipient as this
        Amazon Web Services account, your organization, or an organizational unit (OU) to which this member account
        belongs.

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
        return unwrap(await self._with_raw_response.list_received_grants(x_amz_target, request_options=request_options))

    async def list_received_grants_for_organization(
        self,
        x_amz_target: XAmzTargetListReceivedGrantsForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the grants received for all accounts in the organization.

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
        return unwrap(
            await self._with_raw_response.list_received_grants_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_received_licenses(
        self,
        x_amz_target: XAmzTargetListReceivedLicensesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists received licenses.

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
        return unwrap(
            await self._with_raw_response.list_received_licenses(x_amz_target, request_options=request_options)
        )

    async def list_received_licenses_for_organization(
        self,
        x_amz_target: XAmzTargetListReceivedLicensesForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the licenses received for all accounts in the organization.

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
        return unwrap(
            await self._with_raw_response.list_received_licenses_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_resource_inventory(
        self,
        x_amz_target: XAmzTargetListResourceInventoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists resources managed using Systems Manager inventory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException FailedDependencyException
                FilterLimitExceededException; InvalidParameterValueException RateLimitExceededException
                ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_resource_inventory(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags for the specified resource. For more information about tagging support in License Manager, see
        the TagResource operation.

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
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource1(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> LicenseManagerUserSubscriptionsListTagsForResourceResponse:
        """Returns the list of tags for the specified resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource whose tags you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``LicenseManagerUserSubscriptionsValidationException |
                LicenseManagerUserSubscriptionsResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource1(resource_arn, request_options=request_options)
        )

    async def list_tags_for_resource_aws_license_manager_operations_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> LicenseManagerLinuxSubscriptionsListTagsForResourceResponse:
        """List the metadata tags that are assigned to the specified Amazon Web Services resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource for which to list metadata tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``LicenseManagerLinuxSubscriptionsResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource_aws_license_manager_operations_api(
                resource_arn, request_options=request_options
            ),
        )

    async def list_usage_for_license_configuration(
        self,
        x_amz_target: XAmzTargetListUsageForLicenseConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all license usage records for a license configuration, displaying license consumption details by
        resource at a selected point in time. Use this action to audit the current license consumption for any license
        inventory and configuration.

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
            await self._with_raw_response.list_usage_for_license_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds the specified tags to the specified resource. The following resources support tagging in License
        Manager: Licenses Grants License configurations Report generators

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def tag_resource1(
        self,
        resource_arn: str,
        *,
        body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds tags to a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``LicenseManagerUserSubscriptionsValidationException |
                LicenseManagerUserSubscriptionsResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource1(resource_arn, body=body, request_options=request_options)
        )

    async def tag_resource_aws_license_manager_operations_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add metadata tags to the specified Amazon Web Services resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the Amazon Web Services resource to which to add the
                specified metadata tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``LicenseManagerLinuxSubscriptionsResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource_aws_license_manager_operations_api(
                resource_arn, body=body, request_options=request_options
            ),
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes the specified tags from the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException InvalidParameterValueException; ValidationException
                RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def untag_resource1(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to remove tags from.
            tag_keys: The tag keys to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ``error`` is
                ``LicenseManagerUserSubscriptionsResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource1(resource_arn, tag_keys, request_options=request_options)
        )

    async def untag_resource_aws_license_manager_operations_api(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Remove one or more metadata tag from the specified Amazon Web Services resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the Amazon Web Services resource to remove the metadata tags
                from.
            tag_keys: A list of metadata tag keys to remove from the requested resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ``error`` is
                ``LicenseManagerLinuxSubscriptionsResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource_aws_license_manager_operations_api(
                resource_arn, tag_keys, request_options=request_options
            ),
        )

    async def update_license_specifications_for_resource(
        self,
        x_amz_target: XAmzTargetUpdateLicenseSpecificationsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or removes the specified license configurations for the specified Amazon Web Services resource. You can
        update the license specifications of AMIs, instances, and hosts. You cannot update the license specifications
        for launch templates and CloudFormation templates, as they send license configurations to the operation that
        creates the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException ConflictException InvalidParameterValueException;
                InvalidResourceStateException LicenseUsageException RateLimitExceededException ServerInternalException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_license_specifications_for_resource(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_service_settings(
        self,
        x_amz_target: XAmzTargetUpdateServiceSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates License Manager settings for the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AuthorizationException ConflictException InvalidParameterValueException;
                ValidationException RateLimitExceededException ServerInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_service_settings(x_amz_target, request_options=request_options)
        )

    async def update_service_settings_aws_license_manager_operations_api(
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
            await self._with_raw_response.update_service_settings_aws_license_manager_operations_api(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def check_in_license(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CheckInLicenseErrorBody]:
        """Checks in the specified license. Check in a license when it is no longer in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CheckInLicense"),
            headers=[
                param[XAmzTargetAwsLicenseManagerOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=check_in_license_error_mapper,
            request_options=request_options,
        )

    def checkout_borrow_license(
        self, x_amz_target: XAmzTargetCheckoutBorrowLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CheckoutBorrowLicenseErrorBody]:
        """Checks out the specified license for offline use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CheckoutBorrowLicense"),
            headers=[
                param[XAmzTargetCheckoutBorrowLicenseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=checkout_borrow_license_error_mapper,
            request_options=request_options,
        )

    def checkout_license(
        self, x_amz_target: XAmzTargetCheckoutLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CheckoutLicenseErrorBody]:
        """Checks out the specified license. If the account that created the license is the same that is performing the
        check out, you must specify the account as the beneficiary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CheckoutLicense"),
            headers=[
                param[XAmzTargetCheckoutLicenseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=checkout_license_error_mapper,
            request_options=request_options,
        )

    def create_grant_version(
        self, x_amz_target: XAmzTargetCreateGrantVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateGrantVersionErrorBody]:
        """Creates a new version of the specified grant. For more information, see Granted licenses in License Manager
        in the License Manager User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateGrantVersion"),
            headers=[
                param[XAmzTargetCreateGrantVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_grant_version_error_mapper,
            request_options=request_options,
        )

    def create_license_version(
        self, x_amz_target: XAmzTargetCreateLicenseVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateLicenseVersionErrorBody]:
        """Creates a new version of the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicenseVersion"),
            headers=[
                param[XAmzTargetCreateLicenseVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_license_version_error_mapper,
            request_options=request_options,
        )

    def extend_license_consumption(
        self,
        x_amz_target: XAmzTargetExtendLicenseConsumptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExtendLicenseConsumptionErrorBody]:
        """Extends the expiration date for license consumption.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExtendLicenseConsumption"),
            headers=[
                param[XAmzTargetExtendLicenseConsumptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=extend_license_consumption_error_mapper,
            request_options=request_options,
        )

    def get_access_token(
        self, x_amz_target: XAmzTargetGetAccessTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAccessTokenErrorBody]:
        """Gets a temporary access token to use with AssumeRoleWithWebIdentity. Access tokens are valid for one hour.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAccessToken"),
            headers=[
                param[XAmzTargetGetAccessTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_access_token_error_mapper,
            request_options=request_options,
        )

    def get_license_usage(
        self, x_amz_target: XAmzTargetGetLicenseUsageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLicenseUsageErrorBody]:
        """Gets detailed information about the usage of the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicenseUsage"),
            headers=[
                param[XAmzTargetGetLicenseUsageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_license_usage_error_mapper,
            request_options=request_options,
        )

    def get_service_settings(
        self, x_amz_target: XAmzTargetGetServiceSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetServiceSettingsErrorBody]:
        """Gets the License Manager settings for the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetServiceSettings"),
            headers=[
                param[XAmzTargetGetServiceSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_service_settings_error_mapper,
            request_options=request_options,
        )

    def get_service_settings_aws_license_manager_operations_api(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse,
        GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody,
    ]:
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
            error_mapper=get_service_settings_aws_license_manager_operations_api_error_mapper,
            request_options=request_options,
        )

    def list_assets_for_license_asset_group(
        self,
        x_amz_target: XAmzTargetListAssetsForLicenseAssetGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAssetsForLicenseAssetGroupErrorBody]:
        """Lists assets for a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAssetsForLicenseAssetGroup"),
            headers=[
                param[XAmzTargetListAssetsForLicenseAssetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_assets_for_license_asset_group_error_mapper,
            request_options=request_options,
        )

    def list_associations_for_license_configuration(
        self,
        x_amz_target: XAmzTargetListAssociationsForLicenseConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAssociationsForLicenseConfigurationErrorBody]:
        """Lists the resource associations for the specified license configuration. Resource associations need not
        consume licenses from a license configuration. For example, an AMI or a stopped instance might not consume a
        license (depending on the license rules).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAssociationsForLicenseConfiguration"),
            headers=[
                param[XAmzTargetListAssociationsForLicenseConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_associations_for_license_configuration_error_mapper,
            request_options=request_options,
        )

    def list_distributed_grants(
        self, x_amz_target: XAmzTargetListDistributedGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDistributedGrantsErrorBody]:
        """Lists the grants distributed for the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDistributedGrants"),
            headers=[
                param[XAmzTargetListDistributedGrantsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_distributed_grants_error_mapper,
            request_options=request_options,
        )

    def list_failures_for_license_configuration_operations(
        self,
        x_amz_target: XAmzTargetListFailuresForLicenseConfigurationOperationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFailuresForLicenseConfigurationOperationsErrorBody]:
        """Lists the license configuration operations that failed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFailuresForLicenseConfigurationOperations"),
            headers=[
                param[XAmzTargetListFailuresForLicenseConfigurationOperationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_failures_for_license_configuration_operations_error_mapper,
            request_options=request_options,
        )

    def list_instances(
        self,
        *,
        body: InstanceListInstancesRequest | InstanceListInstancesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInstancesResponse, ListInstancesErrorBody]:
        """Lists the EC2 instances providing user-based subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/instance/ListInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InstanceListInstancesRequest | InstanceListInstancesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInstancesResponse],
            error_mapper=list_instances_error_mapper,
            request_options=request_options,
        )

    def list_license_specifications_for_resource(
        self,
        x_amz_target: XAmzTargetListLicenseSpecificationsForResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseSpecificationsForResourceErrorBody]:
        """Describes the license configurations for the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseSpecificationsForResource"),
            headers=[
                param[XAmzTargetListLicenseSpecificationsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_license_specifications_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_license_versions(
        self, x_amz_target: XAmzTargetListLicenseVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLicenseVersionsErrorBody]:
        """Lists all versions of the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseVersions"),
            headers=[
                param[XAmzTargetListLicenseVersionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_license_versions_error_mapper,
            request_options=request_options,
        )

    def list_received_grants(
        self, x_amz_target: XAmzTargetListReceivedGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListReceivedGrantsErrorBody]:
        """Lists grants that are received. Received grants are grants created while specifying the recipient as this
        Amazon Web Services account, your organization, or an organizational unit (OU) to which this member account
        belongs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListReceivedGrants"),
            headers=[
                param[XAmzTargetListReceivedGrantsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_received_grants_error_mapper,
            request_options=request_options,
        )

    def list_received_grants_for_organization(
        self,
        x_amz_target: XAmzTargetListReceivedGrantsForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListReceivedGrantsForOrganizationErrorBody]:
        """Lists the grants received for all accounts in the organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListReceivedGrantsForOrganization"),
            headers=[
                param[XAmzTargetListReceivedGrantsForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_received_grants_for_organization_error_mapper,
            request_options=request_options,
        )

    def list_received_licenses(
        self, x_amz_target: XAmzTargetListReceivedLicensesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListReceivedLicensesErrorBody]:
        """Lists received licenses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListReceivedLicenses"),
            headers=[
                param[XAmzTargetListReceivedLicensesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_received_licenses_error_mapper,
            request_options=request_options,
        )

    def list_received_licenses_for_organization(
        self,
        x_amz_target: XAmzTargetListReceivedLicensesForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListReceivedLicensesForOrganizationErrorBody]:
        """Lists the licenses received for all accounts in the organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListReceivedLicensesForOrganization"),
            headers=[
                param[XAmzTargetListReceivedLicensesForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_received_licenses_for_organization_error_mapper,
            request_options=request_options,
        )

    def list_resource_inventory(
        self, x_amz_target: XAmzTargetListResourceInventoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListResourceInventoryErrorBody]:
        """Lists resources managed using Systems Manager inventory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListResourceInventory"),
            headers=[
                param[XAmzTargetListResourceInventoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_resource_inventory_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists the tags for the specified resource. For more information about tagging support in License Manager, see
        the TagResource operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource1(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[LicenseManagerUserSubscriptionsListTagsForResourceResponse, ListTagsForResource1ErrorBody]:
        """Returns the list of tags for the specified resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource whose tags you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[LicenseManagerUserSubscriptionsListTagsForResourceResponse],
            error_mapper=list_tags_for_resource1_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource_aws_license_manager_operations_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        LicenseManagerLinuxSubscriptionsListTagsForResourceResponse,
        ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody,
    ]:
        """List the metadata tags that are assigned to the specified Amazon Web Services resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource for which to list metadata tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[LicenseManagerLinuxSubscriptionsListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_aws_license_manager_operations_api_error_mapper,
            request_options=request_options,
        )

    def list_usage_for_license_configuration(
        self,
        x_amz_target: XAmzTargetListUsageForLicenseConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUsageForLicenseConfigurationErrorBody]:
        """Lists all license usage records for a license configuration, displaying license consumption details by
        resource at a selected point in time. Use this action to audit the current license consumption for any license
        inventory and configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListUsageForLicenseConfiguration"),
            headers=[
                param[XAmzTargetListUsageForLicenseConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_usage_for_license_configuration_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds the specified tags to the specified resource. The following resources support tagging in License
        Manager: Licenses Grants License configurations Report generators

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource1(
        self,
        resource_arn: str,
        *,
        body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResource1ErrorBody]:
        """Adds tags to a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequestTagResource | TagsRequestTagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource1_error_mapper,
            request_options=request_options,
        )

    def tag_resource_aws_license_manager_operations_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAwsLicenseManagerOperationsApiErrorBody]:
        """Add metadata tags to the specified Amazon Web Services resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the Amazon Web Services resource to which to add the
                specified metadata tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_aws_license_manager_operations_api_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes the specified tags from the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource1(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResource1ErrorBody]:
        """Removes tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to remove tags from.
            tag_keys: The tag keys to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource1_error_mapper,
            request_options=request_options,
        )

    def untag_resource_aws_license_manager_operations_api(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceAwsLicenseManagerOperationsApiErrorBody]:
        """Remove one or more metadata tag from the specified Amazon Web Services resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the Amazon Web Services resource to remove the metadata tags
                from.
            tag_keys: A list of metadata tag keys to remove from the requested resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_aws_license_manager_operations_api_error_mapper,
            request_options=request_options,
        )

    def update_license_specifications_for_resource(
        self,
        x_amz_target: XAmzTargetUpdateLicenseSpecificationsForResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLicenseSpecificationsForResourceErrorBody]:
        """Adds or removes the specified license configurations for the specified Amazon Web Services resource. You can
        update the license specifications of AMIs, instances, and hosts. You cannot update the license specifications
        for launch templates and CloudFormation templates, as they send license configurations to the operation that
        creates the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLicenseSpecificationsForResource"),
            headers=[
                param[XAmzTargetUpdateLicenseSpecificationsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_license_specifications_for_resource_error_mapper,
            request_options=request_options,
        )

    def update_service_settings(
        self, x_amz_target: XAmzTargetUpdateServiceSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateServiceSettingsErrorBody]:
        """Updates License Manager settings for the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateServiceSettings"),
            headers=[
                param[XAmzTargetUpdateServiceSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_service_settings_error_mapper,
            request_options=request_options,
        )

    def update_service_settings_aws_license_manager_operations_api(
        self,
        *,
        body: SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse,
        UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody,
    ]:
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
            error_mapper=update_service_settings_aws_license_manager_operations_api_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def check_in_license(
        self,
        x_amz_target: XAmzTargetAwsLicenseManagerOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CheckInLicenseErrorBody]:
        """Checks in the specified license. Check in a license when it is no longer in use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CheckInLicense"),
            headers=[
                param[XAmzTargetAwsLicenseManagerOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=check_in_license_error_mapper,
            request_options=request_options,
        )

    async def checkout_borrow_license(
        self,
        x_amz_target: XAmzTargetCheckoutBorrowLicenseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CheckoutBorrowLicenseErrorBody]:
        """Checks out the specified license for offline use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CheckoutBorrowLicense"),
            headers=[
                param[XAmzTargetCheckoutBorrowLicenseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=checkout_borrow_license_error_mapper,
            request_options=request_options,
        )

    async def checkout_license(
        self, x_amz_target: XAmzTargetCheckoutLicenseOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CheckoutLicenseErrorBody]:
        """Checks out the specified license. If the account that created the license is the same that is performing the
        check out, you must specify the account as the beneficiary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CheckoutLicense"),
            headers=[
                param[XAmzTargetCheckoutLicenseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=checkout_license_error_mapper,
            request_options=request_options,
        )

    async def create_grant_version(
        self,
        x_amz_target: XAmzTargetCreateGrantVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGrantVersionErrorBody]:
        """Creates a new version of the specified grant. For more information, see Granted licenses in License Manager
        in the License Manager User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateGrantVersion"),
            headers=[
                param[XAmzTargetCreateGrantVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_grant_version_error_mapper,
            request_options=request_options,
        )

    async def create_license_version(
        self,
        x_amz_target: XAmzTargetCreateLicenseVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLicenseVersionErrorBody]:
        """Creates a new version of the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLicenseVersion"),
            headers=[
                param[XAmzTargetCreateLicenseVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_license_version_error_mapper,
            request_options=request_options,
        )

    async def extend_license_consumption(
        self,
        x_amz_target: XAmzTargetExtendLicenseConsumptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExtendLicenseConsumptionErrorBody]:
        """Extends the expiration date for license consumption.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExtendLicenseConsumption"),
            headers=[
                param[XAmzTargetExtendLicenseConsumptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=extend_license_consumption_error_mapper,
            request_options=request_options,
        )

    async def get_access_token(
        self, x_amz_target: XAmzTargetGetAccessTokenOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAccessTokenErrorBody]:
        """Gets a temporary access token to use with AssumeRoleWithWebIdentity. Access tokens are valid for one hour.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAccessToken"),
            headers=[
                param[XAmzTargetGetAccessTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_access_token_error_mapper,
            request_options=request_options,
        )

    async def get_license_usage(
        self, x_amz_target: XAmzTargetGetLicenseUsageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLicenseUsageErrorBody]:
        """Gets detailed information about the usage of the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLicenseUsage"),
            headers=[
                param[XAmzTargetGetLicenseUsageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_license_usage_error_mapper,
            request_options=request_options,
        )

    async def get_service_settings(
        self,
        x_amz_target: XAmzTargetGetServiceSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetServiceSettingsErrorBody]:
        """Gets the License Manager settings for the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetServiceSettings"),
            headers=[
                param[XAmzTargetGetServiceSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_service_settings_error_mapper,
            request_options=request_options,
        )

    async def get_service_settings_aws_license_manager_operations_api(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse,
        GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody,
    ]:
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
            error_mapper=get_service_settings_aws_license_manager_operations_api_error_mapper,
            request_options=request_options,
        )

    async def list_assets_for_license_asset_group(
        self,
        x_amz_target: XAmzTargetListAssetsForLicenseAssetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAssetsForLicenseAssetGroupErrorBody]:
        """Lists assets for a license asset group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAssetsForLicenseAssetGroup"),
            headers=[
                param[XAmzTargetListAssetsForLicenseAssetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_assets_for_license_asset_group_error_mapper,
            request_options=request_options,
        )

    async def list_associations_for_license_configuration(
        self,
        x_amz_target: XAmzTargetListAssociationsForLicenseConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAssociationsForLicenseConfigurationErrorBody]:
        """Lists the resource associations for the specified license configuration. Resource associations need not
        consume licenses from a license configuration. For example, an AMI or a stopped instance might not consume a
        license (depending on the license rules).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAssociationsForLicenseConfiguration"),
            headers=[
                param[XAmzTargetListAssociationsForLicenseConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_associations_for_license_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_distributed_grants(
        self,
        x_amz_target: XAmzTargetListDistributedGrantsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDistributedGrantsErrorBody]:
        """Lists the grants distributed for the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDistributedGrants"),
            headers=[
                param[XAmzTargetListDistributedGrantsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_distributed_grants_error_mapper,
            request_options=request_options,
        )

    async def list_failures_for_license_configuration_operations(
        self,
        x_amz_target: XAmzTargetListFailuresForLicenseConfigurationOperationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFailuresForLicenseConfigurationOperationsErrorBody]:
        """Lists the license configuration operations that failed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFailuresForLicenseConfigurationOperations"),
            headers=[
                param[XAmzTargetListFailuresForLicenseConfigurationOperationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_failures_for_license_configuration_operations_error_mapper,
            request_options=request_options,
        )

    async def list_instances(
        self,
        *,
        body: InstanceListInstancesRequest | InstanceListInstancesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInstancesResponse, ListInstancesErrorBody]:
        """Lists the EC2 instances providing user-based subscriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/instance/ListInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InstanceListInstancesRequest | InstanceListInstancesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInstancesResponse],
            error_mapper=list_instances_error_mapper,
            request_options=request_options,
        )

    async def list_license_specifications_for_resource(
        self,
        x_amz_target: XAmzTargetListLicenseSpecificationsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseSpecificationsForResourceErrorBody]:
        """Describes the license configurations for the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseSpecificationsForResource"),
            headers=[
                param[XAmzTargetListLicenseSpecificationsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_license_specifications_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_license_versions(
        self,
        x_amz_target: XAmzTargetListLicenseVersionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLicenseVersionsErrorBody]:
        """Lists all versions of the specified license.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLicenseVersions"),
            headers=[
                param[XAmzTargetListLicenseVersionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_license_versions_error_mapper,
            request_options=request_options,
        )

    async def list_received_grants(
        self,
        x_amz_target: XAmzTargetListReceivedGrantsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListReceivedGrantsErrorBody]:
        """Lists grants that are received. Received grants are grants created while specifying the recipient as this
        Amazon Web Services account, your organization, or an organizational unit (OU) to which this member account
        belongs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListReceivedGrants"),
            headers=[
                param[XAmzTargetListReceivedGrantsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_received_grants_error_mapper,
            request_options=request_options,
        )

    async def list_received_grants_for_organization(
        self,
        x_amz_target: XAmzTargetListReceivedGrantsForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListReceivedGrantsForOrganizationErrorBody]:
        """Lists the grants received for all accounts in the organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListReceivedGrantsForOrganization"),
            headers=[
                param[XAmzTargetListReceivedGrantsForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_received_grants_for_organization_error_mapper,
            request_options=request_options,
        )

    async def list_received_licenses(
        self,
        x_amz_target: XAmzTargetListReceivedLicensesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListReceivedLicensesErrorBody]:
        """Lists received licenses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListReceivedLicenses"),
            headers=[
                param[XAmzTargetListReceivedLicensesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_received_licenses_error_mapper,
            request_options=request_options,
        )

    async def list_received_licenses_for_organization(
        self,
        x_amz_target: XAmzTargetListReceivedLicensesForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListReceivedLicensesForOrganizationErrorBody]:
        """Lists the licenses received for all accounts in the organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListReceivedLicensesForOrganization"),
            headers=[
                param[XAmzTargetListReceivedLicensesForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_received_licenses_for_organization_error_mapper,
            request_options=request_options,
        )

    async def list_resource_inventory(
        self,
        x_amz_target: XAmzTargetListResourceInventoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListResourceInventoryErrorBody]:
        """Lists resources managed using Systems Manager inventory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListResourceInventory"),
            headers=[
                param[XAmzTargetListResourceInventoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_resource_inventory_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists the tags for the specified resource. For more information about tagging support in License Manager, see
        the TagResource operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource1(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[LicenseManagerUserSubscriptionsListTagsForResourceResponse, ListTagsForResource1ErrorBody]:
        """Returns the list of tags for the specified resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource whose tags you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[LicenseManagerUserSubscriptionsListTagsForResourceResponse],
            error_mapper=list_tags_for_resource1_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource_aws_license_manager_operations_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        LicenseManagerLinuxSubscriptionsListTagsForResourceResponse,
        ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody,
    ]:
        """List the metadata tags that are assigned to the specified Amazon Web Services resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource for which to list metadata tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[LicenseManagerLinuxSubscriptionsListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_aws_license_manager_operations_api_error_mapper,
            request_options=request_options,
        )

    async def list_usage_for_license_configuration(
        self,
        x_amz_target: XAmzTargetListUsageForLicenseConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUsageForLicenseConfigurationErrorBody]:
        """Lists all license usage records for a license configuration, displaying license consumption details by
        resource at a selected point in time. Use this action to audit the current license consumption for any license
        inventory and configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListUsageForLicenseConfiguration"),
            headers=[
                param[XAmzTargetListUsageForLicenseConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_usage_for_license_configuration_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds the specified tags to the specified resource. The following resources support tagging in License
        Manager: Licenses Grants License configurations Report generators

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource1(
        self,
        resource_arn: str,
        *,
        body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResource1ErrorBody]:
        """Adds tags to a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequestTagResource | TagsRequestTagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource1_error_mapper,
            request_options=request_options,
        )

    async def tag_resource_aws_license_manager_operations_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAwsLicenseManagerOperationsApiErrorBody]:
        """Add metadata tags to the specified Amazon Web Services resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the Amazon Web Services resource to which to add the
                specified metadata tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_aws_license_manager_operations_api_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes the specified tags from the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource1(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResource1ErrorBody]:
        """Removes tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource that you want to remove tags from.
            tag_keys: The tag keys to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_license_manager_identity_provider_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource1_error_mapper,
            request_options=request_options,
        )

    async def untag_resource_aws_license_manager_operations_api(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceAwsLicenseManagerOperationsApiErrorBody]:
        """Remove one or more metadata tag from the specified Amazon Web Services resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the Amazon Web Services resource to remove the metadata tags
                from.
            tag_keys: A list of metadata tag keys to remove from the requested resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_aws_license_manager_operations_api_error_mapper,
            request_options=request_options,
        )

    async def update_license_specifications_for_resource(
        self,
        x_amz_target: XAmzTargetUpdateLicenseSpecificationsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLicenseSpecificationsForResourceErrorBody]:
        """Adds or removes the specified license configurations for the specified Amazon Web Services resource. You can
        update the license specifications of AMIs, instances, and hosts. You cannot update the license specifications
        for launch templates and CloudFormation templates, as they send license configurations to the operation that
        creates the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLicenseSpecificationsForResource"),
            headers=[
                param[XAmzTargetUpdateLicenseSpecificationsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_license_specifications_for_resource_error_mapper,
            request_options=request_options,
        )

    async def update_service_settings(
        self,
        x_amz_target: XAmzTargetUpdateServiceSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateServiceSettingsErrorBody]:
        """Updates License Manager settings for the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateServiceSettings"),
            headers=[
                param[XAmzTargetUpdateServiceSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_service_settings_error_mapper,
            request_options=request_options,
        )

    async def update_service_settings_aws_license_manager_operations_api(
        self,
        *,
        body: SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse,
        UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody,
    ]:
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
            error_mapper=update_service_settings_aws_license_manager_operations_api_error_mapper,
            request_options=request_options,
        )
