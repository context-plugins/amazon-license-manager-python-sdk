<!-- Generated file — do not edit; regenerated with the SDK. -->

# LicenseServerApi — operations

Accessor: `client.license_server_api` · Source: `amazon_license_manager/apis/license_server_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.license_server_api.create_license_server_endpoint

- **Route**: `POST /license-server/CreateLicenseServerEndpoint`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def create_license_server_endpoint(*, body: LicenseServerCreateLicenseServerEndpointRequest | LicenseServerCreateLicenseServerEndpointRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateLicenseServerEndpointResponse`
- **Returns (raw)**: `ApiResult[CreateLicenseServerEndpointResponse, CreateLicenseServerEndpointErrorBody]`
- **Error**: `CreateLicenseServerEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `LicenseManagerUserSubscriptionsConflictException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LicenseServerCreateLicenseServerEndpointRequest` | `amazon_license_manager/models/license_server_create_license_server_endpoint_request.py` |
| `LicenseServerCreateLicenseServerEndpointRequestDict` | `amazon_license_manager/models/license_server_create_license_server_endpoint_request.py` |
| `CreateLicenseServerEndpointResponse` | `amazon_license_manager/models/create_license_server_endpoint_response.py` |
| `CreateLicenseServerEndpointErrorBody` | `amazon_license_manager/errors/create_license_server_endpoint_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `LicenseManagerUserSubscriptionsConflictException` | `amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py` |

### client.license_server_api.delete_license_server_endpoint

- **Route**: `POST /license-server/DeleteLicenseServerEndpoint`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def delete_license_server_endpoint(*, body: LicenseServerDeleteLicenseServerEndpointRequest | LicenseServerDeleteLicenseServerEndpointRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteLicenseServerEndpointResponse`
- **Returns (raw)**: `ApiResult[DeleteLicenseServerEndpointResponse, DeleteLicenseServerEndpointErrorBody]`
- **Error**: `DeleteLicenseServerEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `LicenseManagerUserSubscriptionsConflictException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LicenseServerDeleteLicenseServerEndpointRequest` | `amazon_license_manager/models/license_server_delete_license_server_endpoint_request.py` |
| `LicenseServerDeleteLicenseServerEndpointRequestDict` | `amazon_license_manager/models/license_server_delete_license_server_endpoint_request.py` |
| `DeleteLicenseServerEndpointResponse` | `amazon_license_manager/models/delete_license_server_endpoint_response.py` |
| `DeleteLicenseServerEndpointErrorBody` | `amazon_license_manager/errors/delete_license_server_endpoint_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `LicenseManagerUserSubscriptionsConflictException` | `amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py` |

### client.license_server_api.list_license_server_endpoints

- **Route**: `POST /license-server/ListLicenseServerEndpoints`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def list_license_server_endpoints(*, body: LicenseServerListLicenseServerEndpointsRequest | LicenseServerListLicenseServerEndpointsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListLicenseServerEndpointsResponse`
- **Returns (raw)**: `ApiResult[ListLicenseServerEndpointsResponse, ListLicenseServerEndpointsErrorBody]`
- **Error**: `ListLicenseServerEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `LicenseManagerUserSubscriptionsConflictException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LicenseServerListLicenseServerEndpointsRequest` | `amazon_license_manager/models/license_server_list_license_server_endpoints_request.py` |
| `LicenseServerListLicenseServerEndpointsRequestDict` | `amazon_license_manager/models/license_server_list_license_server_endpoints_request.py` |
| `ListLicenseServerEndpointsResponse` | `amazon_license_manager/models/list_license_server_endpoints_response.py` |
| `ListLicenseServerEndpointsErrorBody` | `amazon_license_manager/errors/list_license_server_endpoints_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `LicenseManagerUserSubscriptionsConflictException` | `amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py` |

