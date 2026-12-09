<!-- Generated file — do not edit; regenerated with the SDK. -->

# LicenseManagerReportGenerator — operations

Accessor: `client.license_manager_report_generator` · Source: `amazon_license_manager/apis/license_manager_report_generator.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.license_manager_report_generator.create_license_manager_report_generator

- **Route**: `POST /#CreateLicenseManagerReportGenerator`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_license_manager_report_generator(x_amz_target: XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLicenseManagerReportGeneratorErrorBody]`
- **Error**: `CreateLicenseManagerReportGeneratorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApiOrStr` | `amazon_license_manager/models/enums/x_amz_target_aws_license_manager_license_manager_report_generator_api.py` |
| `CreateLicenseManagerReportGeneratorErrorBody` | `amazon_license_manager/errors/create_license_manager_report_generator_error.py` |

### client.license_manager_report_generator.delete_license_manager_report_generator

- **Route**: `POST /#DeleteLicenseManagerReportGenerator`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_license_manager_report_generator(x_amz_target: XAmzTargetDeleteLicenseManagerReportGeneratorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLicenseManagerReportGeneratorErrorBody]`
- **Error**: `DeleteLicenseManagerReportGeneratorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLicenseManagerReportGeneratorOrStr` | `amazon_license_manager/models/enums/x_amz_target_delete_license_manager_report_generator.py` |
| `DeleteLicenseManagerReportGeneratorErrorBody` | `amazon_license_manager/errors/delete_license_manager_report_generator_error.py` |

### client.license_manager_report_generator.get_license_manager_report_generator

- **Route**: `POST /#GetLicenseManagerReportGenerator`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_license_manager_report_generator(x_amz_target: XAmzTargetGetLicenseManagerReportGeneratorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLicenseManagerReportGeneratorErrorBody]`
- **Error**: `GetLicenseManagerReportGeneratorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLicenseManagerReportGeneratorOrStr` | `amazon_license_manager/models/enums/x_amz_target_get_license_manager_report_generator.py` |
| `GetLicenseManagerReportGeneratorErrorBody` | `amazon_license_manager/errors/get_license_manager_report_generator_error.py` |

### client.license_manager_report_generator.list_license_manager_report_generators

- **Route**: `POST /#ListLicenseManagerReportGenerators`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_license_manager_report_generators(x_amz_target: XAmzTargetListLicenseManagerReportGeneratorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLicenseManagerReportGeneratorsErrorBody]`
- **Error**: `ListLicenseManagerReportGeneratorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLicenseManagerReportGeneratorsOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_license_manager_report_generators.py` |
| `ListLicenseManagerReportGeneratorsErrorBody` | `amazon_license_manager/errors/list_license_manager_report_generators_error.py` |

### client.license_manager_report_generator.update_license_manager_report_generator

- **Route**: `POST /#UpdateLicenseManagerReportGenerator`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_license_manager_report_generator(x_amz_target: XAmzTargetUpdateLicenseManagerReportGeneratorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLicenseManagerReportGeneratorErrorBody]`
- **Error**: `UpdateLicenseManagerReportGeneratorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLicenseManagerReportGeneratorOrStr` | `amazon_license_manager/models/enums/x_amz_target_update_license_manager_report_generator.py` |
| `UpdateLicenseManagerReportGeneratorErrorBody` | `amazon_license_manager/errors/update_license_manager_report_generator_error.py` |

