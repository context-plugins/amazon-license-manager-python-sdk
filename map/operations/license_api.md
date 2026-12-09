<!-- Generated file — do not edit; regenerated with the SDK. -->

# LicenseApi — operations

Accessor: `client.license_api` · Source: `amazon_license_manager/apis/license_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.license_api.create_license

- **Route**: `POST /#CreateLicense`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_license(x_amz_target: XAmzTargetAwsLicenseManagerLicenseApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLicenseErrorBody]`
- **Error**: `CreateLicenseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsLicenseManagerLicenseApiOrStr` | `amazon_license_manager/models/enums/x_amz_target_aws_license_manager_license_api.py` |
| `CreateLicenseErrorBody` | `amazon_license_manager/errors/create_license_error.py` |

### client.license_api.delete_license

- **Route**: `POST /#DeleteLicense`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_license(x_amz_target: XAmzTargetDeleteLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLicenseErrorBody]`
- **Error**: `DeleteLicenseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLicenseOrStr` | `amazon_license_manager/models/enums/x_amz_target_delete_license.py` |
| `DeleteLicenseErrorBody` | `amazon_license_manager/errors/delete_license_error.py` |

### client.license_api.get_license

- **Route**: `POST /#GetLicense`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_license(x_amz_target: XAmzTargetGetLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLicenseErrorBody]`
- **Error**: `GetLicenseErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLicenseOrStr` | `amazon_license_manager/models/enums/x_amz_target_get_license.py` |
| `GetLicenseErrorBody` | `amazon_license_manager/errors/get_license_error.py` |

### client.license_api.list_licenses

- **Route**: `POST /#ListLicenses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_licenses(x_amz_target: XAmzTargetListLicensesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLicensesErrorBody]`
- **Error**: `ListLicensesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLicensesOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_licenses.py` |
| `ListLicensesErrorBody` | `amazon_license_manager/errors/list_licenses_error.py` |

