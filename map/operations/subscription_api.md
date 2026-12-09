<!-- Generated file — do not edit; regenerated with the SDK. -->

# SubscriptionApi — operations

Accessor: `client.subscription_api` · Source: `amazon_license_manager/apis/subscription_api.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.subscription_api.deregister_subscription_provider

- **Route**: `POST /subscription/DeregisterSubscriptionProvider`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def deregister_subscription_provider(*, body: SubscriptionDeregisterSubscriptionProviderRequest | SubscriptionDeregisterSubscriptionProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeregisterSubscriptionProviderErrorBody]`
- **Error**: `DeregisterSubscriptionProviderErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerLinuxSubscriptionsResourceNotFoundException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionDeregisterSubscriptionProviderRequest` | `amazon_license_manager/models/subscription_deregister_subscription_provider_request.py` |
| `SubscriptionDeregisterSubscriptionProviderRequestDict` | `amazon_license_manager/models/subscription_deregister_subscription_provider_request.py` |
| `DeregisterSubscriptionProviderErrorBody` | `amazon_license_manager/errors/deregister_subscription_provider_error.py` |
| `LicenseManagerLinuxSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_linux_subscriptions_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.subscription_api.get_registered_subscription_provider

- **Route**: `POST /subscription/GetRegisteredSubscriptionProvider`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_registered_subscription_provider(*, body: SubscriptionGetRegisteredSubscriptionProviderRequest | SubscriptionGetRegisteredSubscriptionProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetRegisteredSubscriptionProviderResponse`
- **Returns (raw)**: `ApiResult[GetRegisteredSubscriptionProviderResponse, GetRegisteredSubscriptionProviderErrorBody]`
- **Error**: `GetRegisteredSubscriptionProviderErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerLinuxSubscriptionsResourceNotFoundException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionGetRegisteredSubscriptionProviderRequest` | `amazon_license_manager/models/subscription_get_registered_subscription_provider_request.py` |
| `SubscriptionGetRegisteredSubscriptionProviderRequestDict` | `amazon_license_manager/models/subscription_get_registered_subscription_provider_request.py` |
| `GetRegisteredSubscriptionProviderResponse` | `amazon_license_manager/models/get_registered_subscription_provider_response.py` |
| `GetRegisteredSubscriptionProviderErrorBody` | `amazon_license_manager/errors/get_registered_subscription_provider_error.py` |
| `LicenseManagerLinuxSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_linux_subscriptions_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.subscription_api.get_service_settings2

- **Route**: `POST /subscription/GetServiceSettings`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_service_settings2(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse`
- **Returns (raw)**: `ApiResult[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse, GetServiceSettings2ErrorBody]`
- **Error**: `GetServiceSettings2ErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse` | `amazon_license_manager/models/license_manager_linux_subscriptions_get_service_settings_response.py` |
| `GetServiceSettings2ErrorBody` | `amazon_license_manager/errors/get_service_settings2_error.py` |
| `ThrottlingException` | `amazon_license_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.subscription_api.list_linux_subscription_instances

- **Route**: `POST /subscription/ListLinuxSubscriptionInstances`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_linux_subscription_instances(*, body: SubscriptionListLinuxSubscriptionInstancesRequest | SubscriptionListLinuxSubscriptionInstancesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListLinuxSubscriptionInstancesResponse`
- **Returns (raw)**: `ApiResult[ListLinuxSubscriptionInstancesResponse, ListLinuxSubscriptionInstancesErrorBody]`
- **Error**: `ListLinuxSubscriptionInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionListLinuxSubscriptionInstancesRequest` | `amazon_license_manager/models/subscription_list_linux_subscription_instances_request.py` |
| `SubscriptionListLinuxSubscriptionInstancesRequestDict` | `amazon_license_manager/models/subscription_list_linux_subscription_instances_request.py` |
| `ListLinuxSubscriptionInstancesResponse` | `amazon_license_manager/models/list_linux_subscription_instances_response.py` |
| `ListLinuxSubscriptionInstancesErrorBody` | `amazon_license_manager/errors/list_linux_subscription_instances_error.py` |
| `ThrottlingException` | `amazon_license_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.subscription_api.list_linux_subscriptions

- **Route**: `POST /subscription/ListLinuxSubscriptions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_linux_subscriptions(*, body: SubscriptionListLinuxSubscriptionsRequest | SubscriptionListLinuxSubscriptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListLinuxSubscriptionsResponse`
- **Returns (raw)**: `ApiResult[ListLinuxSubscriptionsResponse, ListLinuxSubscriptionsErrorBody]`
- **Error**: `ListLinuxSubscriptionsErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionListLinuxSubscriptionsRequest` | `amazon_license_manager/models/subscription_list_linux_subscriptions_request.py` |
| `SubscriptionListLinuxSubscriptionsRequestDict` | `amazon_license_manager/models/subscription_list_linux_subscriptions_request.py` |
| `ListLinuxSubscriptionsResponse` | `amazon_license_manager/models/list_linux_subscriptions_response.py` |
| `ListLinuxSubscriptionsErrorBody` | `amazon_license_manager/errors/list_linux_subscriptions_error.py` |
| `ThrottlingException` | `amazon_license_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.subscription_api.list_registered_subscription_providers

- **Route**: `POST /subscription/ListRegisteredSubscriptionProviders`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_registered_subscription_providers(*, body: SubscriptionListRegisteredSubscriptionProvidersRequest | SubscriptionListRegisteredSubscriptionProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListRegisteredSubscriptionProvidersResponse`
- **Returns (raw)**: `ApiResult[ListRegisteredSubscriptionProvidersResponse, ListRegisteredSubscriptionProvidersErrorBody]`
- **Error**: `ListRegisteredSubscriptionProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionListRegisteredSubscriptionProvidersRequest` | `amazon_license_manager/models/subscription_list_registered_subscription_providers_request.py` |
| `SubscriptionListRegisteredSubscriptionProvidersRequestDict` | `amazon_license_manager/models/subscription_list_registered_subscription_providers_request.py` |
| `ListRegisteredSubscriptionProvidersResponse` | `amazon_license_manager/models/list_registered_subscription_providers_response.py` |
| `ListRegisteredSubscriptionProvidersErrorBody` | `amazon_license_manager/errors/list_registered_subscription_providers_error.py` |
| `ThrottlingException` | `amazon_license_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.subscription_api.register_subscription_provider

- **Route**: `POST /subscription/RegisterSubscriptionProvider`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def register_subscription_provider(*, body: SubscriptionRegisterSubscriptionProviderRequest | SubscriptionRegisterSubscriptionProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RegisterSubscriptionProviderResponse`
- **Returns (raw)**: `ApiResult[RegisterSubscriptionProviderResponse, RegisterSubscriptionProviderErrorBody]`
- **Error**: `RegisterSubscriptionProviderErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionRegisterSubscriptionProviderRequest` | `amazon_license_manager/models/subscription_register_subscription_provider_request.py` |
| `SubscriptionRegisterSubscriptionProviderRequestDict` | `amazon_license_manager/models/subscription_register_subscription_provider_request.py` |
| `RegisterSubscriptionProviderResponse` | `amazon_license_manager/models/register_subscription_provider_response.py` |
| `RegisterSubscriptionProviderErrorBody` | `amazon_license_manager/errors/register_subscription_provider_error.py` |
| `ThrottlingException` | `amazon_license_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

### client.subscription_api.update_service_settings2

- **Route**: `POST /subscription/UpdateServiceSettings`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_service_settings2(*, body: SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse`
- **Returns (raw)**: `ApiResult[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse, UpdateServiceSettings2ErrorBody]`
- **Error**: `UpdateServiceSettings2ErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionUpdateServiceSettingsRequest` | `amazon_license_manager/models/subscription_update_service_settings_request.py` |
| `SubscriptionUpdateServiceSettingsRequestDict` | `amazon_license_manager/models/subscription_update_service_settings_request.py` |
| `LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse` | `amazon_license_manager/models/license_manager_linux_subscriptions_update_service_settings_response.py` |
| `UpdateServiceSettings2ErrorBody` | `amazon_license_manager/errors/update_service_settings2_error.py` |
| `ThrottlingException` | `amazon_license_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

