<!-- Generated file — do not edit; regenerated with the SDK. -->

# LicenseConversionTaskApi — operations

Accessor: `client.license_conversion_task_api` · Source: `amazon_license_manager/apis/license_conversion_task_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.license_conversion_task_api.create_license_conversion_task_for_resource

- **Route**: `POST /#CreateLicenseConversionTaskForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_license_conversion_task_for_resource(x_amz_target: XAmzTargetAwsLicenseManagerLicenseConversionTaskApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLicenseConversionTaskForResourceErrorBody]`
- **Error**: `CreateLicenseConversionTaskForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsLicenseManagerLicenseConversionTaskApiOrStr` | `amazon_license_manager/models/enums/x_amz_target_aws_license_manager_license_conversion_task_api.py` |
| `CreateLicenseConversionTaskForResourceErrorBody` | `amazon_license_manager/errors/create_license_conversion_task_for_resource_error.py` |

### client.license_conversion_task_api.get_license_conversion_task

- **Route**: `POST /#GetLicenseConversionTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_license_conversion_task(x_amz_target: XAmzTargetGetLicenseConversionTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLicenseConversionTaskErrorBody]`
- **Error**: `GetLicenseConversionTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLicenseConversionTaskOrStr` | `amazon_license_manager/models/enums/x_amz_target_get_license_conversion_task.py` |
| `GetLicenseConversionTaskErrorBody` | `amazon_license_manager/errors/get_license_conversion_task_error.py` |

### client.license_conversion_task_api.list_license_conversion_tasks

- **Route**: `POST /#ListLicenseConversionTasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_license_conversion_tasks(x_amz_target: XAmzTargetListLicenseConversionTasksOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLicenseConversionTasksErrorBody]`
- **Error**: `ListLicenseConversionTasksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLicenseConversionTasksOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_license_conversion_tasks.py` |
| `ListLicenseConversionTasksErrorBody` | `amazon_license_manager/errors/list_license_conversion_tasks_error.py` |

