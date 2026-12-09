<!-- Generated file — do not edit; regenerated with the SDK. -->

# LicenseAssetGroupApi — operations

Accessor: `client.license_asset_group_api` · Source: `amazon_license_manager/apis/license_asset_group_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.license_asset_group_api.create_license_asset_group

- **Route**: `POST /#CreateLicenseAssetGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_license_asset_group(x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLicenseAssetGroupErrorBody]`
- **Error**: `CreateLicenseAssetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsLicenseManagerLicenseAssetGroupApiOrStr` | `amazon_license_manager/models/enums/x_amz_target_aws_license_manager_license_asset_group_api.py` |
| `CreateLicenseAssetGroupErrorBody` | `amazon_license_manager/errors/create_license_asset_group_error.py` |

### client.license_asset_group_api.delete_license_asset_group

- **Route**: `POST /#DeleteLicenseAssetGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_license_asset_group(x_amz_target: XAmzTargetDeleteLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLicenseAssetGroupErrorBody]`
- **Error**: `DeleteLicenseAssetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLicenseAssetGroupOrStr` | `amazon_license_manager/models/enums/x_amz_target_delete_license_asset_group.py` |
| `DeleteLicenseAssetGroupErrorBody` | `amazon_license_manager/errors/delete_license_asset_group_error.py` |

### client.license_asset_group_api.get_license_asset_group

- **Route**: `POST /#GetLicenseAssetGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_license_asset_group(x_amz_target: XAmzTargetGetLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLicenseAssetGroupErrorBody]`
- **Error**: `GetLicenseAssetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLicenseAssetGroupOrStr` | `amazon_license_manager/models/enums/x_amz_target_get_license_asset_group.py` |
| `GetLicenseAssetGroupErrorBody` | `amazon_license_manager/errors/get_license_asset_group_error.py` |

### client.license_asset_group_api.list_license_asset_groups

- **Route**: `POST /#ListLicenseAssetGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_license_asset_groups(x_amz_target: XAmzTargetListLicenseAssetGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLicenseAssetGroupsErrorBody]`
- **Error**: `ListLicenseAssetGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLicenseAssetGroupsOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_license_asset_groups.py` |
| `ListLicenseAssetGroupsErrorBody` | `amazon_license_manager/errors/list_license_asset_groups_error.py` |

### client.license_asset_group_api.update_license_asset_group

- **Route**: `POST /#UpdateLicenseAssetGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_license_asset_group(x_amz_target: XAmzTargetUpdateLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLicenseAssetGroupErrorBody]`
- **Error**: `UpdateLicenseAssetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLicenseAssetGroupOrStr` | `amazon_license_manager/models/enums/x_amz_target_update_license_asset_group.py` |
| `UpdateLicenseAssetGroupErrorBody` | `amazon_license_manager/errors/update_license_asset_group_error.py` |

