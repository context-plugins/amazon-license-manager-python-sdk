<!-- Generated file — do not edit; regenerated with the SDK. -->

# IdentityProviderApi — operations

Accessor: `client.identity_provider_api` · Source: `amazon_license_manager/apis/identity_provider_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.identity_provider_api.deregister_identity_provider

- **Route**: `POST /identity-provider/DeregisterIdentityProvider`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def deregister_identity_provider(*, body: IdentityProviderDeregisterIdentityProviderRequest | IdentityProviderDeregisterIdentityProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeregisterIdentityProviderResponse`
- **Returns (raw)**: `ApiResult[DeregisterIdentityProviderResponse, DeregisterIdentityProviderErrorBody]`
- **Error**: `DeregisterIdentityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `LicenseManagerUserSubscriptionsConflictException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentityProviderDeregisterIdentityProviderRequest` | `amazon_license_manager/models/identity_provider_deregister_identity_provider_request.py` |
| `IdentityProviderDeregisterIdentityProviderRequestDict` | `amazon_license_manager/models/identity_provider_deregister_identity_provider_request.py` |
| `DeregisterIdentityProviderResponse` | `amazon_license_manager/models/deregister_identity_provider_response.py` |
| `DeregisterIdentityProviderErrorBody` | `amazon_license_manager/errors/deregister_identity_provider_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `LicenseManagerUserSubscriptionsConflictException` | `amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py` |

### client.identity_provider_api.list_identity_providers

- **Route**: `POST /identity-provider/ListIdentityProviders`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def list_identity_providers(*, body: IdentityProviderListIdentityProvidersRequest | IdentityProviderListIdentityProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListIdentityProvidersResponse`
- **Returns (raw)**: `ApiResult[ListIdentityProvidersResponse, ListIdentityProvidersErrorBody]`
- **Error**: `ListIdentityProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `LicenseManagerUserSubscriptionsConflictException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentityProviderListIdentityProvidersRequest` | `amazon_license_manager/models/identity_provider_list_identity_providers_request.py` |
| `IdentityProviderListIdentityProvidersRequestDict` | `amazon_license_manager/models/identity_provider_list_identity_providers_request.py` |
| `ListIdentityProvidersResponse` | `amazon_license_manager/models/list_identity_providers_response.py` |
| `ListIdentityProvidersErrorBody` | `amazon_license_manager/errors/list_identity_providers_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `LicenseManagerUserSubscriptionsConflictException` | `amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py` |

### client.identity_provider_api.register_identity_provider

- **Route**: `POST /identity-provider/RegisterIdentityProvider`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def register_identity_provider(*, body: IdentityProviderRegisterIdentityProviderRequest | IdentityProviderRegisterIdentityProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RegisterIdentityProviderResponse`
- **Returns (raw)**: `ApiResult[RegisterIdentityProviderResponse, RegisterIdentityProviderErrorBody]`
- **Error**: `RegisterIdentityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `LicenseManagerUserSubscriptionsConflictException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentityProviderRegisterIdentityProviderRequest` | `amazon_license_manager/models/identity_provider_register_identity_provider_request.py` |
| `IdentityProviderRegisterIdentityProviderRequestDict` | `amazon_license_manager/models/identity_provider_register_identity_provider_request.py` |
| `RegisterIdentityProviderResponse` | `amazon_license_manager/models/register_identity_provider_response.py` |
| `RegisterIdentityProviderErrorBody` | `amazon_license_manager/errors/register_identity_provider_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `LicenseManagerUserSubscriptionsConflictException` | `amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py` |

### client.identity_provider_api.update_identity_provider_settings

- **Route**: `POST /identity-provider/UpdateIdentityProviderSettings`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def update_identity_provider_settings(*, body: IdentityProviderUpdateIdentityProviderSettingsRequest | IdentityProviderUpdateIdentityProviderSettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateIdentityProviderSettingsResponse`
- **Returns (raw)**: `ApiResult[UpdateIdentityProviderSettingsResponse, UpdateIdentityProviderSettingsErrorBody]`
- **Error**: `UpdateIdentityProviderSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentityProviderUpdateIdentityProviderSettingsRequest` | `amazon_license_manager/models/identity_provider_update_identity_provider_settings_request.py` |
| `IdentityProviderUpdateIdentityProviderSettingsRequestDict` | `amazon_license_manager/models/identity_provider_update_identity_provider_settings_request.py` |
| `UpdateIdentityProviderSettingsResponse` | `amazon_license_manager/models/update_identity_provider_settings_response.py` |
| `UpdateIdentityProviderSettingsErrorBody` | `amazon_license_manager/errors/update_identity_provider_settings_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `InternalServerException` | `amazon_license_manager/models/internal_server_exception.py` |

