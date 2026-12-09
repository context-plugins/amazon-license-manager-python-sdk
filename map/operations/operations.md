<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_license_manager/apis/operations.py` · 35 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.check_in_license

- **Route**: `POST /#CheckInLicense`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def check_in_license(x_amz_target: XAmzTargetAwsLicenseManagerOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CheckInLicenseErrorBody]`
- **Error**: `CheckInLicenseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsLicenseManagerOperationsApiOrStr` | `amazon_license_manager/models/enums/x_amz_target_aws_license_manager_operations_api.py` |
| `CheckInLicenseErrorBody` | `amazon_license_manager/errors/check_in_license_error.py` |

### client.operations.checkout_borrow_license

- **Route**: `POST /#CheckoutBorrowLicense`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def checkout_borrow_license(x_amz_target: XAmzTargetCheckoutBorrowLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CheckoutBorrowLicenseErrorBody]`
- **Error**: `CheckoutBorrowLicenseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCheckoutBorrowLicenseOrStr` | `amazon_license_manager/models/enums/x_amz_target_checkout_borrow_license.py` |
| `CheckoutBorrowLicenseErrorBody` | `amazon_license_manager/errors/checkout_borrow_license_error.py` |

### client.operations.checkout_license

- **Route**: `POST /#CheckoutLicense`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def checkout_license(x_amz_target: XAmzTargetCheckoutLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CheckoutLicenseErrorBody]`
- **Error**: `CheckoutLicenseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCheckoutLicenseOrStr` | `amazon_license_manager/models/enums/x_amz_target_checkout_license.py` |
| `CheckoutLicenseErrorBody` | `amazon_license_manager/errors/checkout_license_error.py` |

### client.operations.create_grant_version

- **Route**: `POST /#CreateGrantVersion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_grant_version(x_amz_target: XAmzTargetCreateGrantVersionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGrantVersionErrorBody]`
- **Error**: `CreateGrantVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateGrantVersionOrStr` | `amazon_license_manager/models/enums/x_amz_target_create_grant_version.py` |
| `CreateGrantVersionErrorBody` | `amazon_license_manager/errors/create_grant_version_error.py` |

### client.operations.create_license_version

- **Route**: `POST /#CreateLicenseVersion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_license_version(x_amz_target: XAmzTargetCreateLicenseVersionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLicenseVersionErrorBody]`
- **Error**: `CreateLicenseVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateLicenseVersionOrStr` | `amazon_license_manager/models/enums/x_amz_target_create_license_version.py` |
| `CreateLicenseVersionErrorBody` | `amazon_license_manager/errors/create_license_version_error.py` |

### client.operations.extend_license_consumption

- **Route**: `POST /#ExtendLicenseConsumption`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def extend_license_consumption(x_amz_target: XAmzTargetExtendLicenseConsumptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExtendLicenseConsumptionErrorBody]`
- **Error**: `ExtendLicenseConsumptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExtendLicenseConsumptionOrStr` | `amazon_license_manager/models/enums/x_amz_target_extend_license_consumption.py` |
| `ExtendLicenseConsumptionErrorBody` | `amazon_license_manager/errors/extend_license_consumption_error.py` |

### client.operations.get_access_token

- **Route**: `POST /#GetAccessToken`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_access_token(x_amz_target: XAmzTargetGetAccessTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAccessTokenErrorBody]`
- **Error**: `GetAccessTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAccessTokenOrStr` | `amazon_license_manager/models/enums/x_amz_target_get_access_token.py` |
| `GetAccessTokenErrorBody` | `amazon_license_manager/errors/get_access_token_error.py` |

### client.operations.get_license_usage

- **Route**: `POST /#GetLicenseUsage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_license_usage(x_amz_target: XAmzTargetGetLicenseUsageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLicenseUsageErrorBody]`
- **Error**: `GetLicenseUsageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLicenseUsageOrStr` | `amazon_license_manager/models/enums/x_amz_target_get_license_usage.py` |
| `GetLicenseUsageErrorBody` | `amazon_license_manager/errors/get_license_usage_error.py` |

### client.operations.get_service_settings

- **Route**: `POST /#GetServiceSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_service_settings(x_amz_target: XAmzTargetGetServiceSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetServiceSettingsErrorBody]`
- **Error**: `GetServiceSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetServiceSettingsOrStr` | `amazon_license_manager/models/enums/x_amz_target_get_service_settings.py` |
| `GetServiceSettingsErrorBody` | `amazon_license_manager/errors/get_service_settings_error.py` |

### client.operations.get_service_settings_aws_license_manager_operations_api

- **Route**: `POST /subscription/GetServiceSettings`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_service_settings_aws_license_manager_operations_api(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse`
- **Returns (raw)**: `ApiResult[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse, GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody]`
- **Error**: `GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse` | `amazon_license_manager/models/license_manager_linux_subscriptions_get_service_settings_response.py` |
| `GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody` | `amazon_license_manager/errors/get_service_settings_aws_license_manager_operations_api_error.py` |
| `ThrottlingException` | `amazon_license_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.operations.list_assets_for_license_asset_group

- **Route**: `POST /#ListAssetsForLicenseAssetGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_assets_for_license_asset_group(x_amz_target: XAmzTargetListAssetsForLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAssetsForLicenseAssetGroupErrorBody]`
- **Error**: `ListAssetsForLicenseAssetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAssetsForLicenseAssetGroupOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_assets_for_license_asset_group.py` |
| `ListAssetsForLicenseAssetGroupErrorBody` | `amazon_license_manager/errors/list_assets_for_license_asset_group_error.py` |

### client.operations.list_associations_for_license_configuration

- **Route**: `POST /#ListAssociationsForLicenseConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_associations_for_license_configuration(x_amz_target: XAmzTargetListAssociationsForLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAssociationsForLicenseConfigurationErrorBody]`
- **Error**: `ListAssociationsForLicenseConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAssociationsForLicenseConfigurationOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_associations_for_license_configuration.py` |
| `ListAssociationsForLicenseConfigurationErrorBody` | `amazon_license_manager/errors/list_associations_for_license_configuration_error.py` |

### client.operations.list_distributed_grants

- **Route**: `POST /#ListDistributedGrants`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_distributed_grants(x_amz_target: XAmzTargetListDistributedGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDistributedGrantsErrorBody]`
- **Error**: `ListDistributedGrantsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDistributedGrantsOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_distributed_grants.py` |
| `ListDistributedGrantsErrorBody` | `amazon_license_manager/errors/list_distributed_grants_error.py` |

### client.operations.list_failures_for_license_configuration_operations

- **Route**: `POST /#ListFailuresForLicenseConfigurationOperations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_failures_for_license_configuration_operations(x_amz_target: XAmzTargetListFailuresForLicenseConfigurationOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFailuresForLicenseConfigurationOperationsErrorBody]`
- **Error**: `ListFailuresForLicenseConfigurationOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFailuresForLicenseConfigurationOperationsOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_failures_for_license_configuration_operations.py` |
| `ListFailuresForLicenseConfigurationOperationsErrorBody` | `amazon_license_manager/errors/list_failures_for_license_configuration_operations_error.py` |

### client.operations.list_instances

- **Route**: `POST /instance/ListInstances`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def list_instances(*, body: InstanceListInstancesRequest | InstanceListInstancesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListInstancesResponse`
- **Returns (raw)**: `ApiResult[ListInstancesResponse, ListInstancesErrorBody]`
- **Error**: `ListInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `LicenseManagerUserSubscriptionsConflictException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceListInstancesRequest` | `amazon_license_manager/models/instance_list_instances_request.py` |
| `InstanceListInstancesRequestDict` | `amazon_license_manager/models/instance_list_instances_request.py` |
| `ListInstancesResponse` | `amazon_license_manager/models/list_instances_response.py` |
| `ListInstancesErrorBody` | `amazon_license_manager/errors/list_instances_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `LicenseManagerUserSubscriptionsConflictException` | `amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py` |

### client.operations.list_license_specifications_for_resource

- **Route**: `POST /#ListLicenseSpecificationsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_license_specifications_for_resource(x_amz_target: XAmzTargetListLicenseSpecificationsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLicenseSpecificationsForResourceErrorBody]`
- **Error**: `ListLicenseSpecificationsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLicenseSpecificationsForResourceOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_license_specifications_for_resource.py` |
| `ListLicenseSpecificationsForResourceErrorBody` | `amazon_license_manager/errors/list_license_specifications_for_resource_error.py` |

### client.operations.list_license_versions

- **Route**: `POST /#ListLicenseVersions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_license_versions(x_amz_target: XAmzTargetListLicenseVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLicenseVersionsErrorBody]`
- **Error**: `ListLicenseVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLicenseVersionsOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_license_versions.py` |
| `ListLicenseVersionsErrorBody` | `amazon_license_manager/errors/list_license_versions_error.py` |

### client.operations.list_received_grants

- **Route**: `POST /#ListReceivedGrants`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_received_grants(x_amz_target: XAmzTargetListReceivedGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListReceivedGrantsErrorBody]`
- **Error**: `ListReceivedGrantsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListReceivedGrantsOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_received_grants.py` |
| `ListReceivedGrantsErrorBody` | `amazon_license_manager/errors/list_received_grants_error.py` |

### client.operations.list_received_grants_for_organization

- **Route**: `POST /#ListReceivedGrantsForOrganization`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_received_grants_for_organization(x_amz_target: XAmzTargetListReceivedGrantsForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListReceivedGrantsForOrganizationErrorBody]`
- **Error**: `ListReceivedGrantsForOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListReceivedGrantsForOrganizationOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_received_grants_for_organization.py` |
| `ListReceivedGrantsForOrganizationErrorBody` | `amazon_license_manager/errors/list_received_grants_for_organization_error.py` |

### client.operations.list_received_licenses

- **Route**: `POST /#ListReceivedLicenses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_received_licenses(x_amz_target: XAmzTargetListReceivedLicensesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListReceivedLicensesErrorBody]`
- **Error**: `ListReceivedLicensesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListReceivedLicensesOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_received_licenses.py` |
| `ListReceivedLicensesErrorBody` | `amazon_license_manager/errors/list_received_licenses_error.py` |

### client.operations.list_received_licenses_for_organization

- **Route**: `POST /#ListReceivedLicensesForOrganization`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_received_licenses_for_organization(x_amz_target: XAmzTargetListReceivedLicensesForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListReceivedLicensesForOrganizationErrorBody]`
- **Error**: `ListReceivedLicensesForOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListReceivedLicensesForOrganizationOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_received_licenses_for_organization.py` |
| `ListReceivedLicensesForOrganizationErrorBody` | `amazon_license_manager/errors/list_received_licenses_for_organization_error.py` |

### client.operations.list_resource_inventory

- **Route**: `POST /#ListResourceInventory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_resource_inventory(x_amz_target: XAmzTargetListResourceInventoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListResourceInventoryErrorBody]`
- **Error**: `ListResourceInventoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 424, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListResourceInventoryOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_resource_inventory.py` |
| `ListResourceInventoryErrorBody` | `amazon_license_manager/errors/list_resource_inventory_error.py` |

### client.operations.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_license_manager/errors/list_tags_for_resource_error.py` |

### client.operations.list_tags_for_resource1

- **Route**: `GET /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def list_tags_for_resource1(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn`
- **Returns (parsed)**: `LicenseManagerUserSubscriptionsListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[LicenseManagerUserSubscriptionsListTagsForResourceResponse, ListTagsForResource1ErrorBody]`
- **Error**: `ListTagsForResource1ErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsValidationException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LicenseManagerUserSubscriptionsListTagsForResourceResponse` | `amazon_license_manager/models/license_manager_user_subscriptions_list_tags_for_resource_response.py` |
| `ListTagsForResource1ErrorBody` | `amazon_license_manager/errors/list_tags_for_resource1_error.py` |
| `LicenseManagerUserSubscriptionsValidationException` | `amazon_license_manager/models/license_manager_user_subscriptions_validation_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.operations.list_tags_for_resource_aws_license_manager_operations_api

- **Route**: `GET /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_tags_for_resource_aws_license_manager_operations_api(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `LicenseManagerLinuxSubscriptionsListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[LicenseManagerLinuxSubscriptionsListTagsForResourceResponse, ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody]`
- **Error**: `ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerLinuxSubscriptionsResourceNotFoundException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LicenseManagerLinuxSubscriptionsListTagsForResourceResponse` | `amazon_license_manager/models/license_manager_linux_subscriptions_list_tags_for_resource_response.py` |
| `ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody` | `amazon_license_manager/errors/list_tags_for_resource_aws_license_manager_operations_api_error.py` |
| `LicenseManagerLinuxSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_linux_subscriptions_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.operations.list_usage_for_license_configuration

- **Route**: `POST /#ListUsageForLicenseConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_usage_for_license_configuration(x_amz_target: XAmzTargetListUsageForLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUsageForLicenseConfigurationErrorBody]`
- **Error**: `ListUsageForLicenseConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListUsageForLicenseConfigurationOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_usage_for_license_configuration.py` |
| `ListUsageForLicenseConfigurationErrorBody` | `amazon_license_manager/errors/list_usage_for_license_configuration_error.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_license_manager/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_license_manager/errors/tag_resource_error.py` |

### client.operations.tag_resource1

- **Route**: `PUT /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def tag_resource1(resource_arn: str, *, body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResource1ErrorBody]`
- **Error**: `TagResource1ErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsValidationException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequestTagResource` | `amazon_license_manager/models/tags_request_tag_resource.py` |
| `TagsRequestTagResourceDict` | `amazon_license_manager/models/tags_request_tag_resource.py` |
| `TagResource1ErrorBody` | `amazon_license_manager/errors/tag_resource1_error.py` |
| `LicenseManagerUserSubscriptionsValidationException` | `amazon_license_manager/models/license_manager_user_subscriptions_validation_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.operations.tag_resource_aws_license_manager_operations_api

- **Route**: `PUT /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def tag_resource_aws_license_manager_operations_api(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceAwsLicenseManagerOperationsApiErrorBody]`
- **Error**: `TagResourceAwsLicenseManagerOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerLinuxSubscriptionsResourceNotFoundException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_license_manager/models/tags_request.py` |
| `TagsRequestDict` | `amazon_license_manager/models/tags_request.py` |
| `TagResourceAwsLicenseManagerOperationsApiErrorBody` | `amazon_license_manager/errors/tag_resource_aws_license_manager_operations_api_error.py` |
| `LicenseManagerLinuxSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_linux_subscriptions_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_license_manager/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_license_manager/errors/untag_resource_error.py` |

### client.operations.untag_resource1

- **Route**: `DELETE /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def untag_resource1(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `ResourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResource1ErrorBody]`
- **Error**: `UntagResource1ErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResource1ErrorBody` | `amazon_license_manager/errors/untag_resource1_error.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.operations.untag_resource_aws_license_manager_operations_api

- **Route**: `DELETE /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def untag_resource_aws_license_manager_operations_api(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `resourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceAwsLicenseManagerOperationsApiErrorBody]`
- **Error**: `UntagResourceAwsLicenseManagerOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerLinuxSubscriptionsResourceNotFoundException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceAwsLicenseManagerOperationsApiErrorBody` | `amazon_license_manager/errors/untag_resource_aws_license_manager_operations_api_error.py` |
| `LicenseManagerLinuxSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_linux_subscriptions_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.operations.update_license_specifications_for_resource

- **Route**: `POST /#UpdateLicenseSpecificationsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_license_specifications_for_resource(x_amz_target: XAmzTargetUpdateLicenseSpecificationsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLicenseSpecificationsForResourceErrorBody]`
- **Error**: `UpdateLicenseSpecificationsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 409, 412, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLicenseSpecificationsForResourceOrStr` | `amazon_license_manager/models/enums/x_amz_target_update_license_specifications_for_resource.py` |
| `UpdateLicenseSpecificationsForResourceErrorBody` | `amazon_license_manager/errors/update_license_specifications_for_resource_error.py` |

### client.operations.update_service_settings

- **Route**: `POST /#UpdateServiceSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_service_settings(x_amz_target: XAmzTargetUpdateServiceSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateServiceSettingsErrorBody]`
- **Error**: `UpdateServiceSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateServiceSettingsOrStr` | `amazon_license_manager/models/enums/x_amz_target_update_service_settings.py` |
| `UpdateServiceSettingsErrorBody` | `amazon_license_manager/errors/update_service_settings_error.py` |

### client.operations.update_service_settings_aws_license_manager_operations_api

- **Route**: `POST /subscription/UpdateServiceSettings`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_service_settings_aws_license_manager_operations_api(*, body: SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse`
- **Returns (raw)**: `ApiResult[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse, UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody]`
- **Error**: `UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionUpdateServiceSettingsRequest` | `amazon_license_manager/models/subscription_update_service_settings_request.py` |
| `SubscriptionUpdateServiceSettingsRequestDict` | `amazon_license_manager/models/subscription_update_service_settings_request.py` |
| `LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse` | `amazon_license_manager/models/license_manager_linux_subscriptions_update_service_settings_response.py` |
| `UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody` | `amazon_license_manager/errors/update_service_settings_aws_license_manager_operations_api_error.py` |
| `ThrottlingException` | `amazon_license_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

