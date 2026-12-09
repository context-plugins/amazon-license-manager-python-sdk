<!-- Generated file — do not edit; regenerated with the SDK. -->

# LicenseConfigurations — operations

Accessor: `client.license_configurations` · Source: `amazon_license_manager/apis/license_configurations.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.license_configurations.create_license_configuration

- **Route**: `POST /#CreateLicenseConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_license_configuration(x_amz_target: XAmzTargetAwsLicenseManagerLicenseConfigurationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLicenseConfigurationErrorBody]`
- **Error**: `CreateLicenseConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsLicenseManagerLicenseConfigurationsApiOrStr` | `amazon_license_manager/models/enums/x_amz_target_aws_license_manager_license_configurations_api.py` |
| `CreateLicenseConfigurationErrorBody` | `amazon_license_manager/errors/create_license_configuration_error.py` |

### client.license_configurations.delete_license_configuration

- **Route**: `POST /#DeleteLicenseConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_license_configuration(x_amz_target: XAmzTargetDeleteLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLicenseConfigurationErrorBody]`
- **Error**: `DeleteLicenseConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLicenseConfigurationOrStr` | `amazon_license_manager/models/enums/x_amz_target_delete_license_configuration.py` |
| `DeleteLicenseConfigurationErrorBody` | `amazon_license_manager/errors/delete_license_configuration_error.py` |

### client.license_configurations.get_license_configuration

- **Route**: `POST /#GetLicenseConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_license_configuration(x_amz_target: XAmzTargetGetLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLicenseConfigurationErrorBody]`
- **Error**: `GetLicenseConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLicenseConfigurationOrStr` | `amazon_license_manager/models/enums/x_amz_target_get_license_configuration.py` |
| `GetLicenseConfigurationErrorBody` | `amazon_license_manager/errors/get_license_configuration_error.py` |

### client.license_configurations.list_license_configurations

- **Route**: `POST /#ListLicenseConfigurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_license_configurations(x_amz_target: XAmzTargetListLicenseConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLicenseConfigurationsErrorBody]`
- **Error**: `ListLicenseConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLicenseConfigurationsOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_license_configurations.py` |
| `ListLicenseConfigurationsErrorBody` | `amazon_license_manager/errors/list_license_configurations_error.py` |

### client.license_configurations.list_license_configurations_for_organization

- **Route**: `POST /#ListLicenseConfigurationsForOrganization`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_license_configurations_for_organization(x_amz_target: XAmzTargetListLicenseConfigurationsForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLicenseConfigurationsForOrganizationErrorBody]`
- **Error**: `ListLicenseConfigurationsForOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLicenseConfigurationsForOrganizationOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_license_configurations_for_organization.py` |
| `ListLicenseConfigurationsForOrganizationErrorBody` | `amazon_license_manager/errors/list_license_configurations_for_organization_error.py` |

### client.license_configurations.update_license_configuration

- **Route**: `POST /#UpdateLicenseConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_license_configuration(x_amz_target: XAmzTargetUpdateLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLicenseConfigurationErrorBody]`
- **Error**: `UpdateLicenseConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLicenseConfigurationOrStr` | `amazon_license_manager/models/enums/x_amz_target_update_license_configuration.py` |
| `UpdateLicenseConfigurationErrorBody` | `amazon_license_manager/errors/update_license_configuration_error.py` |

