# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonLicenseManagerClient](amazon_license_manager/client.py)

## GrantApi

> Source: [GrantApi](amazon_license_manager/apis/grant_api.py)

<details>
<summary><code>def accept_grant(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AcceptGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts the specified grant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.grant_api.with_raw_response.accept_grant(XAmzTarget.AWS_LICENSE_MANAGER_ACCEPT_GRANT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptGrantErrorBody
```

**Async**

```python
result = await async_client.grant_api.with_raw_response.accept_grant(XAmzTarget.AWS_LICENSE_MANAGER_ACCEPT_GRANT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_license_manager/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [AcceptGrantErrorBody](amazon_license_manager/errors/accept_grant_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AcceptGrantErrorBody](amazon_license_manager/errors/accept_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_grant(x_amz_target: XAmzTargetCreateGrantOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a grant for the specified license. A grant shares the use of license entitlements with a specific Amazon Web Services account, an organization, or an organizational unit (OU). For more information, see Granted licenses in License Manager in the License Manager User Guide. Set the type of grant with the GrantType field: BuyerGrant - The default grant type, created by the seller when a customer subscribes to a product. The seller creates a license for the subscription and a buyer grant for the customer. With a buyer grant, the customer can use, consume, and distribute the license, according to the permissions the seller sets in the product contract. DelegateGrant - A delegate grant gives the grantee read-only visibility into the licenses and grants that you have distributed to buyers for a product. The grantee can monitor that activity on your behalf, and can also listen for the related Amazon EventBridge events. A delegate grant conveys no entitlement to use the licenses, and its only allowed operation is ListReceivedLicenses. You must create the delegate grant, and its license, from the same Amazon Web Services account that you used to create those buyer licenses and grants

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.grant_api.with_raw_response.create_grant(XAmzTargetCreateGrant.AWS_LICENSE_MANAGER_CREATE_GRANT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGrantErrorBody
```

**Async**

```python
result = await async_client.grant_api.with_raw_response.create_grant(
    XAmzTargetCreateGrant.AWS_LICENSE_MANAGER_CREATE_GRANT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateGrantOrStr](amazon_license_manager/models/enums/x_amz_target_create_grant.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [CreateGrantErrorBody](amazon_license_manager/errors/create_grant_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGrantErrorBody](amazon_license_manager/errors/create_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_grant(x_amz_target: XAmzTargetDeleteGrantOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified grant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.grant_api.with_raw_response.delete_grant(XAmzTargetDeleteGrant.AWS_LICENSE_MANAGER_DELETE_GRANT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGrantErrorBody
```

**Async**

```python
result = await async_client.grant_api.with_raw_response.delete_grant(
    XAmzTargetDeleteGrant.AWS_LICENSE_MANAGER_DELETE_GRANT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteGrantOrStr](amazon_license_manager/models/enums/x_amz_target_delete_grant.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [DeleteGrantErrorBody](amazon_license_manager/errors/delete_grant_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteGrantErrorBody](amazon_license_manager/errors/delete_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_grant(x_amz_target: XAmzTargetGetGrantOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets detailed information about the specified grant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.grant_api.with_raw_response.get_grant(XAmzTargetGetGrant.AWS_LICENSE_MANAGER_GET_GRANT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGrantErrorBody
```

**Async**

```python
result = await async_client.grant_api.with_raw_response.get_grant(XAmzTargetGetGrant.AWS_LICENSE_MANAGER_GET_GRANT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetGrantOrStr](amazon_license_manager/models/enums/x_amz_target_get_grant.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [GetGrantErrorBody](amazon_license_manager/errors/get_grant_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetGrantErrorBody](amazon_license_manager/errors/get_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reject_grant(x_amz_target: XAmzTargetRejectGrantOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RejectGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rejects the specified grant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.grant_api.with_raw_response.reject_grant(XAmzTargetRejectGrant.AWS_LICENSE_MANAGER_REJECT_GRANT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectGrantErrorBody
```

**Async**

```python
result = await async_client.grant_api.with_raw_response.reject_grant(
    XAmzTargetRejectGrant.AWS_LICENSE_MANAGER_REJECT_GRANT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRejectGrantOrStr](amazon_license_manager/models/enums/x_amz_target_reject_grant.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [RejectGrantErrorBody](amazon_license_manager/errors/reject_grant_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RejectGrantErrorBody](amazon_license_manager/errors/reject_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## IdentityProviderApi

> Source: [IdentityProviderApi](amazon_license_manager/apis/identity_provider_api.py)

<details>
<summary><code>def deregister_identity_provider(*, body: IdentityProviderDeregisterIdentityProviderRequest | IdentityProviderDeregisterIdentityProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeregisterIdentityProviderResponse, DeregisterIdentityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deregisters the Active Directory identity provider from License Manager user-based subscriptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.identity_provider_api.with_raw_response.deregister_identity_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeregisterIdentityProviderResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterIdentityProviderErrorBody
```

**Async**

```python
result = await async_client.identity_provider_api.with_raw_response.deregister_identity_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeregisterIdentityProviderResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterIdentityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[IdentityProviderDeregisterIdentityProviderRequest](amazon_license_manager/models/identity_provider_deregister_identity_provider_request.py) \| [IdentityProviderDeregisterIdentityProviderRequestDict](amazon_license_manager/models/identity_provider_deregister_identity_provider_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[DeregisterIdentityProviderResponse](amazon_license_manager/models/deregister_identity_provider_response.py), [DeregisterIdentityProviderErrorBody](amazon_license_manager/errors/deregister_identity_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeregisterIdentityProviderResponse](amazon_license_manager/models/deregister_identity_provider_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeregisterIdentityProviderErrorBody](amazon_license_manager/errors/deregister_identity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[LicenseManagerUserSubscriptionsConflictException](amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_identity_providers(*, body: IdentityProviderListIdentityProvidersRequest | IdentityProviderListIdentityProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListIdentityProvidersResponse, ListIdentityProvidersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Active Directory identity providers for user-based subscriptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.identity_provider_api.with_raw_response.list_identity_providers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIdentityProvidersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdentityProvidersErrorBody
```

**Async**

```python
result = await async_client.identity_provider_api.with_raw_response.list_identity_providers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIdentityProvidersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdentityProvidersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[IdentityProviderListIdentityProvidersRequest](amazon_license_manager/models/identity_provider_list_identity_providers_request.py) \| [IdentityProviderListIdentityProvidersRequestDict](amazon_license_manager/models/identity_provider_list_identity_providers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[ListIdentityProvidersResponse](amazon_license_manager/models/list_identity_providers_response.py), [ListIdentityProvidersErrorBody](amazon_license_manager/errors/list_identity_providers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListIdentityProvidersResponse](amazon_license_manager/models/list_identity_providers_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListIdentityProvidersErrorBody](amazon_license_manager/errors/list_identity_providers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[LicenseManagerUserSubscriptionsConflictException](amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_identity_provider(*, body: IdentityProviderRegisterIdentityProviderRequest | IdentityProviderRegisterIdentityProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RegisterIdentityProviderResponse, RegisterIdentityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers an identity provider for user-based subscriptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.identity_provider_api.with_raw_response.register_identity_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterIdentityProviderResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterIdentityProviderErrorBody
```

**Async**

```python
result = await async_client.identity_provider_api.with_raw_response.register_identity_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterIdentityProviderResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterIdentityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[IdentityProviderRegisterIdentityProviderRequest](amazon_license_manager/models/identity_provider_register_identity_provider_request.py) \| [IdentityProviderRegisterIdentityProviderRequestDict](amazon_license_manager/models/identity_provider_register_identity_provider_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[RegisterIdentityProviderResponse](amazon_license_manager/models/register_identity_provider_response.py), [RegisterIdentityProviderErrorBody](amazon_license_manager/errors/register_identity_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RegisterIdentityProviderResponse](amazon_license_manager/models/register_identity_provider_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RegisterIdentityProviderErrorBody](amazon_license_manager/errors/register_identity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[LicenseManagerUserSubscriptionsConflictException](amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_identity_provider_settings(*, body: IdentityProviderUpdateIdentityProviderSettingsRequest | IdentityProviderUpdateIdentityProviderSettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateIdentityProviderSettingsResponse, UpdateIdentityProviderSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates additional product configuration settings for the registered identity provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.identity_provider_api.with_raw_response.update_identity_provider_settings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIdentityProviderSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIdentityProviderSettingsErrorBody
```

**Async**

```python
result = await async_client.identity_provider_api.with_raw_response.update_identity_provider_settings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIdentityProviderSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIdentityProviderSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[IdentityProviderUpdateIdentityProviderSettingsRequest](amazon_license_manager/models/identity_provider_update_identity_provider_settings_request.py) \| [IdentityProviderUpdateIdentityProviderSettingsRequestDict](amazon_license_manager/models/identity_provider_update_identity_provider_settings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[UpdateIdentityProviderSettingsResponse](amazon_license_manager/models/update_identity_provider_settings_response.py), [UpdateIdentityProviderSettingsErrorBody](amazon_license_manager/errors/update_identity_provider_settings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateIdentityProviderSettingsResponse](amazon_license_manager/models/update_identity_provider_settings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIdentityProviderSettingsErrorBody](amazon_license_manager/errors/update_identity_provider_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LicenseApi

> Source: [LicenseApi](amazon_license_manager/apis/license_api.py)

<details>
<summary><code>def create_license(x_amz_target: XAmzTargetAwsLicenseManagerLicenseApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLicenseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a license.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_api.with_raw_response.create_license(
    XAmzTargetAwsLicenseManagerLicenseApi.AWS_LICENSE_MANAGER_CREATE_LICENSE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseErrorBody
```

**Async**

```python
result = await async_client.license_api.with_raw_response.create_license(
    XAmzTargetAwsLicenseManagerLicenseApi.AWS_LICENSE_MANAGER_CREATE_LICENSE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsLicenseManagerLicenseApiOrStr](amazon_license_manager/models/enums/x_amz_target_aws_license_manager_license_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [CreateLicenseErrorBody](amazon_license_manager/errors/create_license_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLicenseErrorBody](amazon_license_manager/errors/create_license_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_license(x_amz_target: XAmzTargetDeleteLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLicenseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified license.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_api.with_raw_response.delete_license(XAmzTargetDeleteLicense.AWS_LICENSE_MANAGER_DELETE_LICENSE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLicenseErrorBody
```

**Async**

```python
result = await async_client.license_api.with_raw_response.delete_license(
    XAmzTargetDeleteLicense.AWS_LICENSE_MANAGER_DELETE_LICENSE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLicenseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLicenseOrStr](amazon_license_manager/models/enums/x_amz_target_delete_license.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [DeleteLicenseErrorBody](amazon_license_manager/errors/delete_license_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLicenseErrorBody](amazon_license_manager/errors/delete_license_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_license(x_amz_target: XAmzTargetGetLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLicenseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets detailed information about the specified license.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_api.with_raw_response.get_license(XAmzTargetGetLicense.AWS_LICENSE_MANAGER_GET_LICENSE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseErrorBody
```

**Async**

```python
result = await async_client.license_api.with_raw_response.get_license(
    XAmzTargetGetLicense.AWS_LICENSE_MANAGER_GET_LICENSE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLicenseOrStr](amazon_license_manager/models/enums/x_amz_target_get_license.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [GetLicenseErrorBody](amazon_license_manager/errors/get_license_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLicenseErrorBody](amazon_license_manager/errors/get_license_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_licenses(x_amz_target: XAmzTargetListLicensesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLicensesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the licenses for your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_api.with_raw_response.list_licenses(XAmzTargetListLicenses.AWS_LICENSE_MANAGER_LIST_LICENSES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicensesErrorBody
```

**Async**

```python
result = await async_client.license_api.with_raw_response.list_licenses(
    XAmzTargetListLicenses.AWS_LICENSE_MANAGER_LIST_LICENSES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicensesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLicensesOrStr](amazon_license_manager/models/enums/x_amz_target_list_licenses.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListLicensesErrorBody](amazon_license_manager/errors/list_licenses_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLicensesErrorBody](amazon_license_manager/errors/list_licenses_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LicenseAssetGroupApi

> Source: [LicenseAssetGroupApi](amazon_license_manager/apis/license_asset_group_api.py)

<details>
<summary><code>def create_license_asset_group(x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLicenseAssetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a license asset group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_asset_group_api.with_raw_response.create_license_asset_group(
    XAmzTargetAwsLicenseManagerLicenseAssetGroupApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_ASSET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseAssetGroupErrorBody
```

**Async**

```python
result = await async_client.license_asset_group_api.with_raw_response.create_license_asset_group(
    XAmzTargetAwsLicenseManagerLicenseAssetGroupApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_ASSET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseAssetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsLicenseManagerLicenseAssetGroupApiOrStr](amazon_license_manager/models/enums/x_amz_target_aws_license_manager_license_asset_group_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [CreateLicenseAssetGroupErrorBody](amazon_license_manager/errors/create_license_asset_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLicenseAssetGroupErrorBody](amazon_license_manager/errors/create_license_asset_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_license_asset_group(x_amz_target: XAmzTargetDeleteLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLicenseAssetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a license asset group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_asset_group_api.with_raw_response.delete_license_asset_group(
    XAmzTargetDeleteLicenseAssetGroup.AWS_LICENSE_MANAGER_DELETE_LICENSE_ASSET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLicenseAssetGroupErrorBody
```

**Async**

```python
result = await async_client.license_asset_group_api.with_raw_response.delete_license_asset_group(
    XAmzTargetDeleteLicenseAssetGroup.AWS_LICENSE_MANAGER_DELETE_LICENSE_ASSET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLicenseAssetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLicenseAssetGroupOrStr](amazon_license_manager/models/enums/x_amz_target_delete_license_asset_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [DeleteLicenseAssetGroupErrorBody](amazon_license_manager/errors/delete_license_asset_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLicenseAssetGroupErrorBody](amazon_license_manager/errors/delete_license_asset_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_license_asset_group(x_amz_target: XAmzTargetGetLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLicenseAssetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a license asset group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_asset_group_api.with_raw_response.get_license_asset_group(
    XAmzTargetGetLicenseAssetGroup.AWS_LICENSE_MANAGER_GET_LICENSE_ASSET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseAssetGroupErrorBody
```

**Async**

```python
result = await async_client.license_asset_group_api.with_raw_response.get_license_asset_group(
    XAmzTargetGetLicenseAssetGroup.AWS_LICENSE_MANAGER_GET_LICENSE_ASSET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseAssetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLicenseAssetGroupOrStr](amazon_license_manager/models/enums/x_amz_target_get_license_asset_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [GetLicenseAssetGroupErrorBody](amazon_license_manager/errors/get_license_asset_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLicenseAssetGroupErrorBody](amazon_license_manager/errors/get_license_asset_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_license_asset_groups(x_amz_target: XAmzTargetListLicenseAssetGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLicenseAssetGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists license asset groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_asset_group_api.with_raw_response.list_license_asset_groups(
    XAmzTargetListLicenseAssetGroups.AWS_LICENSE_MANAGER_LIST_LICENSE_ASSET_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseAssetGroupsErrorBody
```

**Async**

```python
result = await async_client.license_asset_group_api.with_raw_response.list_license_asset_groups(
    XAmzTargetListLicenseAssetGroups.AWS_LICENSE_MANAGER_LIST_LICENSE_ASSET_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseAssetGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLicenseAssetGroupsOrStr](amazon_license_manager/models/enums/x_amz_target_list_license_asset_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListLicenseAssetGroupsErrorBody](amazon_license_manager/errors/list_license_asset_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLicenseAssetGroupsErrorBody](amazon_license_manager/errors/list_license_asset_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_license_asset_group(x_amz_target: XAmzTargetUpdateLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLicenseAssetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a license asset group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_asset_group_api.with_raw_response.update_license_asset_group(
    XAmzTargetUpdateLicenseAssetGroup.AWS_LICENSE_MANAGER_UPDATE_LICENSE_ASSET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLicenseAssetGroupErrorBody
```

**Async**

```python
result = await async_client.license_asset_group_api.with_raw_response.update_license_asset_group(
    XAmzTargetUpdateLicenseAssetGroup.AWS_LICENSE_MANAGER_UPDATE_LICENSE_ASSET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLicenseAssetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLicenseAssetGroupOrStr](amazon_license_manager/models/enums/x_amz_target_update_license_asset_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [UpdateLicenseAssetGroupErrorBody](amazon_license_manager/errors/update_license_asset_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLicenseAssetGroupErrorBody](amazon_license_manager/errors/update_license_asset_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LicenseAssetRulesetApi

> Source: [LicenseAssetRulesetApi](amazon_license_manager/apis/license_asset_ruleset_api.py)

<details>
<summary><code>def create_license_asset_ruleset(x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetRulesetApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLicenseAssetRulesetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a license asset ruleset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_asset_ruleset_api.with_raw_response.create_license_asset_ruleset(
    XAmzTargetAwsLicenseManagerLicenseAssetRulesetApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_ASSET_RULESET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseAssetRulesetErrorBody
```

**Async**

```python
result = await async_client.license_asset_ruleset_api.with_raw_response.create_license_asset_ruleset(
    XAmzTargetAwsLicenseManagerLicenseAssetRulesetApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_ASSET_RULESET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseAssetRulesetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsLicenseManagerLicenseAssetRulesetApiOrStr](amazon_license_manager/models/enums/x_amz_target_aws_license_manager_license_asset_ruleset_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [CreateLicenseAssetRulesetErrorBody](amazon_license_manager/errors/create_license_asset_ruleset_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLicenseAssetRulesetErrorBody](amazon_license_manager/errors/create_license_asset_ruleset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_license_asset_ruleset(x_amz_target: XAmzTargetDeleteLicenseAssetRulesetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLicenseAssetRulesetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a license asset ruleset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_asset_ruleset_api.with_raw_response.delete_license_asset_ruleset(
    XAmzTargetDeleteLicenseAssetRuleset.AWS_LICENSE_MANAGER_DELETE_LICENSE_ASSET_RULESET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLicenseAssetRulesetErrorBody
```

**Async**

```python
result = await async_client.license_asset_ruleset_api.with_raw_response.delete_license_asset_ruleset(
    XAmzTargetDeleteLicenseAssetRuleset.AWS_LICENSE_MANAGER_DELETE_LICENSE_ASSET_RULESET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLicenseAssetRulesetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLicenseAssetRulesetOrStr](amazon_license_manager/models/enums/x_amz_target_delete_license_asset_ruleset.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [DeleteLicenseAssetRulesetErrorBody](amazon_license_manager/errors/delete_license_asset_ruleset_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLicenseAssetRulesetErrorBody](amazon_license_manager/errors/delete_license_asset_ruleset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_license_asset_ruleset(x_amz_target: XAmzTargetGetLicenseAssetRulesetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLicenseAssetRulesetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a license asset ruleset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_asset_ruleset_api.with_raw_response.get_license_asset_ruleset(
    XAmzTargetGetLicenseAssetRuleset.AWS_LICENSE_MANAGER_GET_LICENSE_ASSET_RULESET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseAssetRulesetErrorBody
```

**Async**

```python
result = await async_client.license_asset_ruleset_api.with_raw_response.get_license_asset_ruleset(
    XAmzTargetGetLicenseAssetRuleset.AWS_LICENSE_MANAGER_GET_LICENSE_ASSET_RULESET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseAssetRulesetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLicenseAssetRulesetOrStr](amazon_license_manager/models/enums/x_amz_target_get_license_asset_ruleset.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [GetLicenseAssetRulesetErrorBody](amazon_license_manager/errors/get_license_asset_ruleset_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLicenseAssetRulesetErrorBody](amazon_license_manager/errors/get_license_asset_ruleset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_license_asset_rulesets(x_amz_target: XAmzTargetListLicenseAssetRulesetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLicenseAssetRulesetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists license asset rulesets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_asset_ruleset_api.with_raw_response.list_license_asset_rulesets(
    XAmzTargetListLicenseAssetRulesets.AWS_LICENSE_MANAGER_LIST_LICENSE_ASSET_RULESETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseAssetRulesetsErrorBody
```

**Async**

```python
result = await async_client.license_asset_ruleset_api.with_raw_response.list_license_asset_rulesets(
    XAmzTargetListLicenseAssetRulesets.AWS_LICENSE_MANAGER_LIST_LICENSE_ASSET_RULESETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseAssetRulesetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLicenseAssetRulesetsOrStr](amazon_license_manager/models/enums/x_amz_target_list_license_asset_rulesets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListLicenseAssetRulesetsErrorBody](amazon_license_manager/errors/list_license_asset_rulesets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLicenseAssetRulesetsErrorBody](amazon_license_manager/errors/list_license_asset_rulesets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_license_asset_ruleset(x_amz_target: XAmzTargetUpdateLicenseAssetRulesetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLicenseAssetRulesetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a license asset ruleset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_asset_ruleset_api.with_raw_response.update_license_asset_ruleset(
    XAmzTargetUpdateLicenseAssetRuleset.AWS_LICENSE_MANAGER_UPDATE_LICENSE_ASSET_RULESET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLicenseAssetRulesetErrorBody
```

**Async**

```python
result = await async_client.license_asset_ruleset_api.with_raw_response.update_license_asset_ruleset(
    XAmzTargetUpdateLicenseAssetRuleset.AWS_LICENSE_MANAGER_UPDATE_LICENSE_ASSET_RULESET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLicenseAssetRulesetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLicenseAssetRulesetOrStr](amazon_license_manager/models/enums/x_amz_target_update_license_asset_ruleset.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [UpdateLicenseAssetRulesetErrorBody](amazon_license_manager/errors/update_license_asset_ruleset_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLicenseAssetRulesetErrorBody](amazon_license_manager/errors/update_license_asset_ruleset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LicenseConfigurations

> Source: [LicenseConfigurations](amazon_license_manager/apis/license_configurations.py)

<details>
<summary><code>def create_license_configuration(x_amz_target: XAmzTargetAwsLicenseManagerLicenseConfigurationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLicenseConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a license configuration. A license configuration is an abstraction of a customer license agreement that can be consumed and enforced by License Manager. Components include specifications for the license type (licensing by instance, socket, CPU, or vCPU), allowed tenancy (shared tenancy, Dedicated Instance, Dedicated Host, or all of these), license affinity to host (how long a license must be associated with a host), and the number of licenses purchased and used.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_configurations.with_raw_response.create_license_configuration(
    XAmzTargetAwsLicenseManagerLicenseConfigurationsApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseConfigurationErrorBody
```

**Async**

```python
result = await async_client.license_configurations.with_raw_response.create_license_configuration(
    XAmzTargetAwsLicenseManagerLicenseConfigurationsApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsLicenseManagerLicenseConfigurationsApiOrStr](amazon_license_manager/models/enums/x_amz_target_aws_license_manager_license_configurations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [CreateLicenseConfigurationErrorBody](amazon_license_manager/errors/create_license_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLicenseConfigurationErrorBody](amazon_license_manager/errors/create_license_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_license_configuration(x_amz_target: XAmzTargetDeleteLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLicenseConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified license configuration. You cannot delete a license configuration that is in use.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_configurations.with_raw_response.delete_license_configuration(
    XAmzTargetDeleteLicenseConfiguration.AWS_LICENSE_MANAGER_DELETE_LICENSE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLicenseConfigurationErrorBody
```

**Async**

```python
result = await async_client.license_configurations.with_raw_response.delete_license_configuration(
    XAmzTargetDeleteLicenseConfiguration.AWS_LICENSE_MANAGER_DELETE_LICENSE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLicenseConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLicenseConfigurationOrStr](amazon_license_manager/models/enums/x_amz_target_delete_license_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [DeleteLicenseConfigurationErrorBody](amazon_license_manager/errors/delete_license_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLicenseConfigurationErrorBody](amazon_license_manager/errors/delete_license_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_license_configuration(x_amz_target: XAmzTargetGetLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLicenseConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets detailed information about the specified license configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_configurations.with_raw_response.get_license_configuration(
    XAmzTargetGetLicenseConfiguration.AWS_LICENSE_MANAGER_GET_LICENSE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseConfigurationErrorBody
```

**Async**

```python
result = await async_client.license_configurations.with_raw_response.get_license_configuration(
    XAmzTargetGetLicenseConfiguration.AWS_LICENSE_MANAGER_GET_LICENSE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLicenseConfigurationOrStr](amazon_license_manager/models/enums/x_amz_target_get_license_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [GetLicenseConfigurationErrorBody](amazon_license_manager/errors/get_license_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLicenseConfigurationErrorBody](amazon_license_manager/errors/get_license_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_license_configurations(x_amz_target: XAmzTargetListLicenseConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLicenseConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the license configurations for your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_configurations.with_raw_response.list_license_configurations(
    XAmzTargetListLicenseConfigurations.AWS_LICENSE_MANAGER_LIST_LICENSE_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseConfigurationsErrorBody
```

**Async**

```python
result = await async_client.license_configurations.with_raw_response.list_license_configurations(
    XAmzTargetListLicenseConfigurations.AWS_LICENSE_MANAGER_LIST_LICENSE_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLicenseConfigurationsOrStr](amazon_license_manager/models/enums/x_amz_target_list_license_configurations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListLicenseConfigurationsErrorBody](amazon_license_manager/errors/list_license_configurations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLicenseConfigurationsErrorBody](amazon_license_manager/errors/list_license_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_license_configurations_for_organization(x_amz_target: XAmzTargetListLicenseConfigurationsForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLicenseConfigurationsForOrganizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists license configurations for an organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_configurations.with_raw_response.list_license_configurations_for_organization(
    XAmzTargetListLicenseConfigurationsForOrganization.AWS_LICENSE_MANAGER_LIST_LICENSE_CONFIGURATIONS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseConfigurationsForOrganizationErrorBody
```

**Async**

```python
result = await async_client.license_configurations.with_raw_response.list_license_configurations_for_organization(
    XAmzTargetListLicenseConfigurationsForOrganization.AWS_LICENSE_MANAGER_LIST_LICENSE_CONFIGURATIONS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseConfigurationsForOrganizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLicenseConfigurationsForOrganizationOrStr](amazon_license_manager/models/enums/x_amz_target_list_license_configurations_for_organization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListLicenseConfigurationsForOrganizationErrorBody](amazon_license_manager/errors/list_license_configurations_for_organization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLicenseConfigurationsForOrganizationErrorBody](amazon_license_manager/errors/list_license_configurations_for_organization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_license_configuration(x_amz_target: XAmzTargetUpdateLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLicenseConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the attributes of an existing license configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_configurations.with_raw_response.update_license_configuration(
    XAmzTargetUpdateLicenseConfiguration.AWS_LICENSE_MANAGER_UPDATE_LICENSE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLicenseConfigurationErrorBody
```

**Async**

```python
result = await async_client.license_configurations.with_raw_response.update_license_configuration(
    XAmzTargetUpdateLicenseConfiguration.AWS_LICENSE_MANAGER_UPDATE_LICENSE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLicenseConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLicenseConfigurationOrStr](amazon_license_manager/models/enums/x_amz_target_update_license_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [UpdateLicenseConfigurationErrorBody](amazon_license_manager/errors/update_license_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLicenseConfigurationErrorBody](amazon_license_manager/errors/update_license_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LicenseConversionTaskApi

> Source: [LicenseConversionTaskApi](amazon_license_manager/apis/license_conversion_task_api.py)

<details>
<summary><code>def create_license_conversion_task_for_resource(x_amz_target: XAmzTargetAwsLicenseManagerLicenseConversionTaskApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLicenseConversionTaskForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new license conversion task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_conversion_task_api.with_raw_response.create_license_conversion_task_for_resource(
    XAmzTargetAwsLicenseManagerLicenseConversionTaskApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_CONVERSION_TASK_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseConversionTaskForResourceErrorBody
```

**Async**

```python
result = await async_client.license_conversion_task_api.with_raw_response.create_license_conversion_task_for_resource(
    XAmzTargetAwsLicenseManagerLicenseConversionTaskApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_CONVERSION_TASK_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseConversionTaskForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsLicenseManagerLicenseConversionTaskApiOrStr](amazon_license_manager/models/enums/x_amz_target_aws_license_manager_license_conversion_task_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [CreateLicenseConversionTaskForResourceErrorBody](amazon_license_manager/errors/create_license_conversion_task_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLicenseConversionTaskForResourceErrorBody](amazon_license_manager/errors/create_license_conversion_task_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_license_conversion_task(x_amz_target: XAmzTargetGetLicenseConversionTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLicenseConversionTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified license type conversion task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_conversion_task_api.with_raw_response.get_license_conversion_task(
    XAmzTargetGetLicenseConversionTask.AWS_LICENSE_MANAGER_GET_LICENSE_CONVERSION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseConversionTaskErrorBody
```

**Async**

```python
result = await async_client.license_conversion_task_api.with_raw_response.get_license_conversion_task(
    XAmzTargetGetLicenseConversionTask.AWS_LICENSE_MANAGER_GET_LICENSE_CONVERSION_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseConversionTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLicenseConversionTaskOrStr](amazon_license_manager/models/enums/x_amz_target_get_license_conversion_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [GetLicenseConversionTaskErrorBody](amazon_license_manager/errors/get_license_conversion_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLicenseConversionTaskErrorBody](amazon_license_manager/errors/get_license_conversion_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_license_conversion_tasks(x_amz_target: XAmzTargetListLicenseConversionTasksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLicenseConversionTasksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the license type conversion tasks for your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_conversion_task_api.with_raw_response.list_license_conversion_tasks(
    XAmzTargetListLicenseConversionTasks.AWS_LICENSE_MANAGER_LIST_LICENSE_CONVERSION_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseConversionTasksErrorBody
```

**Async**

```python
result = await async_client.license_conversion_task_api.with_raw_response.list_license_conversion_tasks(
    XAmzTargetListLicenseConversionTasks.AWS_LICENSE_MANAGER_LIST_LICENSE_CONVERSION_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseConversionTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLicenseConversionTasksOrStr](amazon_license_manager/models/enums/x_amz_target_list_license_conversion_tasks.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListLicenseConversionTasksErrorBody](amazon_license_manager/errors/list_license_conversion_tasks_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLicenseConversionTasksErrorBody](amazon_license_manager/errors/list_license_conversion_tasks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LicenseManagerReportGenerator

> Source: [LicenseManagerReportGenerator](amazon_license_manager/apis/license_manager_report_generator.py)

<details>
<summary><code>def create_license_manager_report_generator(x_amz_target: XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLicenseManagerReportGeneratorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a report generator.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_manager_report_generator.with_raw_response.create_license_manager_report_generator(
    XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_MANAGER_REPORT_GENERATOR,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseManagerReportGeneratorErrorBody
```

**Async**

```python
result = await async_client.license_manager_report_generator.with_raw_response.create_license_manager_report_generator(
    XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_MANAGER_REPORT_GENERATOR,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseManagerReportGeneratorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApiOrStr](amazon_license_manager/models/enums/x_amz_target_aws_license_manager_license_manager_report_generator_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [CreateLicenseManagerReportGeneratorErrorBody](amazon_license_manager/errors/create_license_manager_report_generator_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLicenseManagerReportGeneratorErrorBody](amazon_license_manager/errors/create_license_manager_report_generator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_license_manager_report_generator(x_amz_target: XAmzTargetDeleteLicenseManagerReportGeneratorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLicenseManagerReportGeneratorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified report generator. This action deletes the report generator, which stops it from generating future reports. The action cannot be reversed. It has no effect on the previous reports from this generator.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_manager_report_generator.with_raw_response.delete_license_manager_report_generator(
    XAmzTargetDeleteLicenseManagerReportGenerator.AWS_LICENSE_MANAGER_DELETE_LICENSE_MANAGER_REPORT_GENERATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLicenseManagerReportGeneratorErrorBody
```

**Async**

```python
result = await async_client.license_manager_report_generator.with_raw_response.delete_license_manager_report_generator(
    XAmzTargetDeleteLicenseManagerReportGenerator.AWS_LICENSE_MANAGER_DELETE_LICENSE_MANAGER_REPORT_GENERATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLicenseManagerReportGeneratorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLicenseManagerReportGeneratorOrStr](amazon_license_manager/models/enums/x_amz_target_delete_license_manager_report_generator.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [DeleteLicenseManagerReportGeneratorErrorBody](amazon_license_manager/errors/delete_license_manager_report_generator_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLicenseManagerReportGeneratorErrorBody](amazon_license_manager/errors/delete_license_manager_report_generator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_license_manager_report_generator(x_amz_target: XAmzTargetGetLicenseManagerReportGeneratorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLicenseManagerReportGeneratorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified report generator.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_manager_report_generator.with_raw_response.get_license_manager_report_generator(
    XAmzTargetGetLicenseManagerReportGenerator.AWS_LICENSE_MANAGER_GET_LICENSE_MANAGER_REPORT_GENERATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseManagerReportGeneratorErrorBody
```

**Async**

```python
result = await async_client.license_manager_report_generator.with_raw_response.get_license_manager_report_generator(
    XAmzTargetGetLicenseManagerReportGenerator.AWS_LICENSE_MANAGER_GET_LICENSE_MANAGER_REPORT_GENERATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseManagerReportGeneratorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLicenseManagerReportGeneratorOrStr](amazon_license_manager/models/enums/x_amz_target_get_license_manager_report_generator.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [GetLicenseManagerReportGeneratorErrorBody](amazon_license_manager/errors/get_license_manager_report_generator_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLicenseManagerReportGeneratorErrorBody](amazon_license_manager/errors/get_license_manager_report_generator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_license_manager_report_generators(x_amz_target: XAmzTargetListLicenseManagerReportGeneratorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLicenseManagerReportGeneratorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the report generators for your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_manager_report_generator.with_raw_response.list_license_manager_report_generators(
    XAmzTargetListLicenseManagerReportGenerators.AWS_LICENSE_MANAGER_LIST_LICENSE_MANAGER_REPORT_GENERATORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseManagerReportGeneratorsErrorBody
```

**Async**

```python
result = await async_client.license_manager_report_generator.with_raw_response.list_license_manager_report_generators(
    XAmzTargetListLicenseManagerReportGenerators.AWS_LICENSE_MANAGER_LIST_LICENSE_MANAGER_REPORT_GENERATORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseManagerReportGeneratorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLicenseManagerReportGeneratorsOrStr](amazon_license_manager/models/enums/x_amz_target_list_license_manager_report_generators.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListLicenseManagerReportGeneratorsErrorBody](amazon_license_manager/errors/list_license_manager_report_generators_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLicenseManagerReportGeneratorsErrorBody](amazon_license_manager/errors/list_license_manager_report_generators_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_license_manager_report_generator(x_amz_target: XAmzTargetUpdateLicenseManagerReportGeneratorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLicenseManagerReportGeneratorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a report generator. After you make changes to a report generator, it starts generating new reports within 60 minutes of being updated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_manager_report_generator.with_raw_response.update_license_manager_report_generator(
    XAmzTargetUpdateLicenseManagerReportGenerator.AWS_LICENSE_MANAGER_UPDATE_LICENSE_MANAGER_REPORT_GENERATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLicenseManagerReportGeneratorErrorBody
```

**Async**

```python
result = await async_client.license_manager_report_generator.with_raw_response.update_license_manager_report_generator(
    XAmzTargetUpdateLicenseManagerReportGenerator.AWS_LICENSE_MANAGER_UPDATE_LICENSE_MANAGER_REPORT_GENERATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLicenseManagerReportGeneratorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLicenseManagerReportGeneratorOrStr](amazon_license_manager/models/enums/x_amz_target_update_license_manager_report_generator.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [UpdateLicenseManagerReportGeneratorErrorBody](amazon_license_manager/errors/update_license_manager_report_generator_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLicenseManagerReportGeneratorErrorBody](amazon_license_manager/errors/update_license_manager_report_generator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LicenseServerApi

> Source: [LicenseServerApi](amazon_license_manager/apis/license_server_api.py)

<details>
<summary><code>def create_license_server_endpoint(*, body: LicenseServerCreateLicenseServerEndpointRequest | LicenseServerCreateLicenseServerEndpointRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateLicenseServerEndpointResponse, CreateLicenseServerEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a network endpoint for the Remote Desktop Services (RDS) license server.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_server_api.with_raw_response.create_license_server_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLicenseServerEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseServerEndpointErrorBody
```

**Async**

```python
result = await async_client.license_server_api.with_raw_response.create_license_server_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLicenseServerEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseServerEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[LicenseServerCreateLicenseServerEndpointRequest](amazon_license_manager/models/license_server_create_license_server_endpoint_request.py) \| [LicenseServerCreateLicenseServerEndpointRequestDict](amazon_license_manager/models/license_server_create_license_server_endpoint_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[CreateLicenseServerEndpointResponse](amazon_license_manager/models/create_license_server_endpoint_response.py), [CreateLicenseServerEndpointErrorBody](amazon_license_manager/errors/create_license_server_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateLicenseServerEndpointResponse](amazon_license_manager/models/create_license_server_endpoint_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateLicenseServerEndpointErrorBody](amazon_license_manager/errors/create_license_server_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[LicenseManagerUserSubscriptionsConflictException](amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_license_server_endpoint(*, body: LicenseServerDeleteLicenseServerEndpointRequest | LicenseServerDeleteLicenseServerEndpointRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteLicenseServerEndpointResponse, DeleteLicenseServerEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a LicenseServerEndpoint resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_server_api.with_raw_response.delete_license_server_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteLicenseServerEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLicenseServerEndpointErrorBody
```

**Async**

```python
result = await async_client.license_server_api.with_raw_response.delete_license_server_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteLicenseServerEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLicenseServerEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[LicenseServerDeleteLicenseServerEndpointRequest](amazon_license_manager/models/license_server_delete_license_server_endpoint_request.py) \| [LicenseServerDeleteLicenseServerEndpointRequestDict](amazon_license_manager/models/license_server_delete_license_server_endpoint_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[DeleteLicenseServerEndpointResponse](amazon_license_manager/models/delete_license_server_endpoint_response.py), [DeleteLicenseServerEndpointErrorBody](amazon_license_manager/errors/delete_license_server_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteLicenseServerEndpointResponse](amazon_license_manager/models/delete_license_server_endpoint_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteLicenseServerEndpointErrorBody](amazon_license_manager/errors/delete_license_server_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[LicenseManagerUserSubscriptionsConflictException](amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_license_server_endpoints(*, body: LicenseServerListLicenseServerEndpointsRequest | LicenseServerListLicenseServerEndpointsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListLicenseServerEndpointsResponse, ListLicenseServerEndpointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the Remote Desktop Services (RDS) License Server endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.license_server_api.with_raw_response.list_license_server_endpoints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLicenseServerEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseServerEndpointsErrorBody
```

**Async**

```python
result = await async_client.license_server_api.with_raw_response.list_license_server_endpoints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLicenseServerEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseServerEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[LicenseServerListLicenseServerEndpointsRequest](amazon_license_manager/models/license_server_list_license_server_endpoints_request.py) \| [LicenseServerListLicenseServerEndpointsRequestDict](amazon_license_manager/models/license_server_list_license_server_endpoints_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[ListLicenseServerEndpointsResponse](amazon_license_manager/models/list_license_server_endpoints_response.py), [ListLicenseServerEndpointsErrorBody](amazon_license_manager/errors/list_license_server_endpoints_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListLicenseServerEndpointsResponse](amazon_license_manager/models/list_license_server_endpoints_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListLicenseServerEndpointsErrorBody](amazon_license_manager/errors/list_license_server_endpoints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 500 | <code>[LicenseManagerUserSubscriptionsConflictException](amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_license_manager/apis/operations.py)

<details>
<summary><code>def check_in_license(x_amz_target: XAmzTargetAwsLicenseManagerOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CheckInLicenseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks in the specified license. Check in a license when it is no longer in use.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.check_in_license(
    XAmzTargetAwsLicenseManagerOperationsApi.AWS_LICENSE_MANAGER_CHECK_IN_LICENSE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckInLicenseErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.check_in_license(
    XAmzTargetAwsLicenseManagerOperationsApi.AWS_LICENSE_MANAGER_CHECK_IN_LICENSE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckInLicenseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsLicenseManagerOperationsApiOrStr](amazon_license_manager/models/enums/x_amz_target_aws_license_manager_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [CheckInLicenseErrorBody](amazon_license_manager/errors/check_in_license_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CheckInLicenseErrorBody](amazon_license_manager/errors/check_in_license_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def checkout_borrow_license(x_amz_target: XAmzTargetCheckoutBorrowLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CheckoutBorrowLicenseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks out the specified license for offline use.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.checkout_borrow_license(
    XAmzTargetCheckoutBorrowLicense.AWS_LICENSE_MANAGER_CHECKOUT_BORROW_LICENSE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckoutBorrowLicenseErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.checkout_borrow_license(
    XAmzTargetCheckoutBorrowLicense.AWS_LICENSE_MANAGER_CHECKOUT_BORROW_LICENSE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckoutBorrowLicenseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCheckoutBorrowLicenseOrStr](amazon_license_manager/models/enums/x_amz_target_checkout_borrow_license.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [CheckoutBorrowLicenseErrorBody](amazon_license_manager/errors/checkout_borrow_license_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CheckoutBorrowLicenseErrorBody](amazon_license_manager/errors/checkout_borrow_license_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def checkout_license(x_amz_target: XAmzTargetCheckoutLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CheckoutLicenseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks out the specified license. If the account that created the license is the same that is performing the check out, you must specify the account as the beneficiary.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.checkout_license(
    XAmzTargetCheckoutLicense.AWS_LICENSE_MANAGER_CHECKOUT_LICENSE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckoutLicenseErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.checkout_license(
    XAmzTargetCheckoutLicense.AWS_LICENSE_MANAGER_CHECKOUT_LICENSE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CheckoutLicenseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCheckoutLicenseOrStr](amazon_license_manager/models/enums/x_amz_target_checkout_license.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [CheckoutLicenseErrorBody](amazon_license_manager/errors/checkout_license_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CheckoutLicenseErrorBody](amazon_license_manager/errors/checkout_license_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_grant_version(x_amz_target: XAmzTargetCreateGrantVersionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGrantVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new version of the specified grant. For more information, see Granted licenses in License Manager in the License Manager User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_grant_version(
    XAmzTargetCreateGrantVersion.AWS_LICENSE_MANAGER_CREATE_GRANT_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGrantVersionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_grant_version(
    XAmzTargetCreateGrantVersion.AWS_LICENSE_MANAGER_CREATE_GRANT_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGrantVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateGrantVersionOrStr](amazon_license_manager/models/enums/x_amz_target_create_grant_version.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [CreateGrantVersionErrorBody](amazon_license_manager/errors/create_grant_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGrantVersionErrorBody](amazon_license_manager/errors/create_grant_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_license_version(x_amz_target: XAmzTargetCreateLicenseVersionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLicenseVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new version of the specified license.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_license_version(
    XAmzTargetCreateLicenseVersion.AWS_LICENSE_MANAGER_CREATE_LICENSE_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseVersionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_license_version(
    XAmzTargetCreateLicenseVersion.AWS_LICENSE_MANAGER_CREATE_LICENSE_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLicenseVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateLicenseVersionOrStr](amazon_license_manager/models/enums/x_amz_target_create_license_version.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [CreateLicenseVersionErrorBody](amazon_license_manager/errors/create_license_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLicenseVersionErrorBody](amazon_license_manager/errors/create_license_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def extend_license_consumption(x_amz_target: XAmzTargetExtendLicenseConsumptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExtendLicenseConsumptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Extends the expiration date for license consumption.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.extend_license_consumption(
    XAmzTargetExtendLicenseConsumption.AWS_LICENSE_MANAGER_EXTEND_LICENSE_CONSUMPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExtendLicenseConsumptionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.extend_license_consumption(
    XAmzTargetExtendLicenseConsumption.AWS_LICENSE_MANAGER_EXTEND_LICENSE_CONSUMPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExtendLicenseConsumptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExtendLicenseConsumptionOrStr](amazon_license_manager/models/enums/x_amz_target_extend_license_consumption.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ExtendLicenseConsumptionErrorBody](amazon_license_manager/errors/extend_license_consumption_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExtendLicenseConsumptionErrorBody](amazon_license_manager/errors/extend_license_consumption_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_token(x_amz_target: XAmzTargetGetAccessTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAccessTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a temporary access token to use with AssumeRoleWithWebIdentity. Access tokens are valid for one hour.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_access_token(
    XAmzTargetGetAccessToken.AWS_LICENSE_MANAGER_GET_ACCESS_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessTokenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_access_token(
    XAmzTargetGetAccessToken.AWS_LICENSE_MANAGER_GET_ACCESS_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAccessTokenOrStr](amazon_license_manager/models/enums/x_amz_target_get_access_token.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [GetAccessTokenErrorBody](amazon_license_manager/errors/get_access_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAccessTokenErrorBody](amazon_license_manager/errors/get_access_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_license_usage(x_amz_target: XAmzTargetGetLicenseUsageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLicenseUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets detailed information about the usage of the specified license.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_license_usage(
    XAmzTargetGetLicenseUsage.AWS_LICENSE_MANAGER_GET_LICENSE_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseUsageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_license_usage(
    XAmzTargetGetLicenseUsage.AWS_LICENSE_MANAGER_GET_LICENSE_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLicenseUsageOrStr](amazon_license_manager/models/enums/x_amz_target_get_license_usage.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [GetLicenseUsageErrorBody](amazon_license_manager/errors/get_license_usage_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLicenseUsageErrorBody](amazon_license_manager/errors/get_license_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_service_settings(x_amz_target: XAmzTargetGetServiceSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetServiceSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the License Manager settings for the current Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_service_settings(
    XAmzTargetGetServiceSettings.AWS_LICENSE_MANAGER_GET_SERVICE_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceSettingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_service_settings(
    XAmzTargetGetServiceSettings.AWS_LICENSE_MANAGER_GET_SERVICE_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetServiceSettingsOrStr](amazon_license_manager/models/enums/x_amz_target_get_service_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [GetServiceSettingsErrorBody](amazon_license_manager/errors/get_service_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetServiceSettingsErrorBody](amazon_license_manager/errors/get_service_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_service_settings_aws_license_manager_operations_api(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse, GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Linux subscriptions service settings for your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_service_settings_aws_license_manager_operations_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_service_settings_aws_license_manager_operations_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse](amazon_license_manager/models/license_manager_linux_subscriptions_get_service_settings_response.py), [GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/get_service_settings_aws_license_manager_operations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse](amazon_license_manager/models/license_manager_linux_subscriptions_get_service_settings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/get_service_settings_aws_license_manager_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ThrottlingException](amazon_license_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_assets_for_license_asset_group(x_amz_target: XAmzTargetListAssetsForLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAssetsForLicenseAssetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists assets for a license asset group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_assets_for_license_asset_group(
    XAmzTargetListAssetsForLicenseAssetGroup.AWS_LICENSE_MANAGER_LIST_ASSETS_FOR_LICENSE_ASSET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssetsForLicenseAssetGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_assets_for_license_asset_group(
    XAmzTargetListAssetsForLicenseAssetGroup.AWS_LICENSE_MANAGER_LIST_ASSETS_FOR_LICENSE_ASSET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssetsForLicenseAssetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAssetsForLicenseAssetGroupOrStr](amazon_license_manager/models/enums/x_amz_target_list_assets_for_license_asset_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListAssetsForLicenseAssetGroupErrorBody](amazon_license_manager/errors/list_assets_for_license_asset_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAssetsForLicenseAssetGroupErrorBody](amazon_license_manager/errors/list_assets_for_license_asset_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_associations_for_license_configuration(x_amz_target: XAmzTargetListAssociationsForLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAssociationsForLicenseConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the resource associations for the specified license configuration. Resource associations need not consume licenses from a license configuration. For example, an AMI or a stopped instance might not consume a license (depending on the license rules).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_associations_for_license_configuration(
    XAmzTargetListAssociationsForLicenseConfiguration.AWS_LICENSE_MANAGER_LIST_ASSOCIATIONS_FOR_LICENSE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssociationsForLicenseConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_associations_for_license_configuration(
    XAmzTargetListAssociationsForLicenseConfiguration.AWS_LICENSE_MANAGER_LIST_ASSOCIATIONS_FOR_LICENSE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssociationsForLicenseConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAssociationsForLicenseConfigurationOrStr](amazon_license_manager/models/enums/x_amz_target_list_associations_for_license_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListAssociationsForLicenseConfigurationErrorBody](amazon_license_manager/errors/list_associations_for_license_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAssociationsForLicenseConfigurationErrorBody](amazon_license_manager/errors/list_associations_for_license_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_distributed_grants(x_amz_target: XAmzTargetListDistributedGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDistributedGrantsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the grants distributed for the specified license.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_distributed_grants(
    XAmzTargetListDistributedGrants.AWS_LICENSE_MANAGER_LIST_DISTRIBUTED_GRANTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDistributedGrantsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_distributed_grants(
    XAmzTargetListDistributedGrants.AWS_LICENSE_MANAGER_LIST_DISTRIBUTED_GRANTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDistributedGrantsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDistributedGrantsOrStr](amazon_license_manager/models/enums/x_amz_target_list_distributed_grants.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListDistributedGrantsErrorBody](amazon_license_manager/errors/list_distributed_grants_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDistributedGrantsErrorBody](amazon_license_manager/errors/list_distributed_grants_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_failures_for_license_configuration_operations(x_amz_target: XAmzTargetListFailuresForLicenseConfigurationOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListFailuresForLicenseConfigurationOperationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the license configuration operations that failed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_failures_for_license_configuration_operations(
    XAmzTargetListFailuresForLicenseConfigurationOperations.AWS_LICENSE_MANAGER_LIST_FAILURES_FOR_LICENSE_CONFIGURATION_OPERATIONS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFailuresForLicenseConfigurationOperationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_failures_for_license_configuration_operations(
    XAmzTargetListFailuresForLicenseConfigurationOperations.AWS_LICENSE_MANAGER_LIST_FAILURES_FOR_LICENSE_CONFIGURATION_OPERATIONS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFailuresForLicenseConfigurationOperationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFailuresForLicenseConfigurationOperationsOrStr](amazon_license_manager/models/enums/x_amz_target_list_failures_for_license_configuration_operations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListFailuresForLicenseConfigurationOperationsErrorBody](amazon_license_manager/errors/list_failures_for_license_configuration_operations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListFailuresForLicenseConfigurationOperationsErrorBody](amazon_license_manager/errors/list_failures_for_license_configuration_operations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instances(*, body: InstanceListInstancesRequest | InstanceListInstancesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListInstancesResponse, ListInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the EC2 instances providing user-based subscriptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_instances()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInstancesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstancesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_instances()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInstancesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InstanceListInstancesRequest](amazon_license_manager/models/instance_list_instances_request.py) \| [InstanceListInstancesRequestDict](amazon_license_manager/models/instance_list_instances_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[ListInstancesResponse](amazon_license_manager/models/list_instances_response.py), [ListInstancesErrorBody](amazon_license_manager/errors/list_instances_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListInstancesResponse](amazon_license_manager/models/list_instances_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListInstancesErrorBody](amazon_license_manager/errors/list_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[LicenseManagerUserSubscriptionsConflictException](amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_license_specifications_for_resource(x_amz_target: XAmzTargetListLicenseSpecificationsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLicenseSpecificationsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the license configurations for the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_license_specifications_for_resource(
    XAmzTargetListLicenseSpecificationsForResource.AWS_LICENSE_MANAGER_LIST_LICENSE_SPECIFICATIONS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseSpecificationsForResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_license_specifications_for_resource(
    XAmzTargetListLicenseSpecificationsForResource.AWS_LICENSE_MANAGER_LIST_LICENSE_SPECIFICATIONS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseSpecificationsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLicenseSpecificationsForResourceOrStr](amazon_license_manager/models/enums/x_amz_target_list_license_specifications_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListLicenseSpecificationsForResourceErrorBody](amazon_license_manager/errors/list_license_specifications_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLicenseSpecificationsForResourceErrorBody](amazon_license_manager/errors/list_license_specifications_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_license_versions(x_amz_target: XAmzTargetListLicenseVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLicenseVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all versions of the specified license.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_license_versions(
    XAmzTargetListLicenseVersions.AWS_LICENSE_MANAGER_LIST_LICENSE_VERSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseVersionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_license_versions(
    XAmzTargetListLicenseVersions.AWS_LICENSE_MANAGER_LIST_LICENSE_VERSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLicenseVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLicenseVersionsOrStr](amazon_license_manager/models/enums/x_amz_target_list_license_versions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListLicenseVersionsErrorBody](amazon_license_manager/errors/list_license_versions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLicenseVersionsErrorBody](amazon_license_manager/errors/list_license_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_received_grants(x_amz_target: XAmzTargetListReceivedGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListReceivedGrantsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists grants that are received. Received grants are grants created while specifying the recipient as this Amazon Web Services account, your organization, or an organizational unit (OU) to which this member account belongs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_received_grants(
    XAmzTargetListReceivedGrants.AWS_LICENSE_MANAGER_LIST_RECEIVED_GRANTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReceivedGrantsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_received_grants(
    XAmzTargetListReceivedGrants.AWS_LICENSE_MANAGER_LIST_RECEIVED_GRANTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReceivedGrantsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListReceivedGrantsOrStr](amazon_license_manager/models/enums/x_amz_target_list_received_grants.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListReceivedGrantsErrorBody](amazon_license_manager/errors/list_received_grants_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListReceivedGrantsErrorBody](amazon_license_manager/errors/list_received_grants_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_received_grants_for_organization(x_amz_target: XAmzTargetListReceivedGrantsForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListReceivedGrantsForOrganizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the grants received for all accounts in the organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_received_grants_for_organization(
    XAmzTargetListReceivedGrantsForOrganization.AWS_LICENSE_MANAGER_LIST_RECEIVED_GRANTS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReceivedGrantsForOrganizationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_received_grants_for_organization(
    XAmzTargetListReceivedGrantsForOrganization.AWS_LICENSE_MANAGER_LIST_RECEIVED_GRANTS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReceivedGrantsForOrganizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListReceivedGrantsForOrganizationOrStr](amazon_license_manager/models/enums/x_amz_target_list_received_grants_for_organization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListReceivedGrantsForOrganizationErrorBody](amazon_license_manager/errors/list_received_grants_for_organization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListReceivedGrantsForOrganizationErrorBody](amazon_license_manager/errors/list_received_grants_for_organization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_received_licenses(x_amz_target: XAmzTargetListReceivedLicensesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListReceivedLicensesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists received licenses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_received_licenses(
    XAmzTargetListReceivedLicenses.AWS_LICENSE_MANAGER_LIST_RECEIVED_LICENSES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReceivedLicensesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_received_licenses(
    XAmzTargetListReceivedLicenses.AWS_LICENSE_MANAGER_LIST_RECEIVED_LICENSES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReceivedLicensesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListReceivedLicensesOrStr](amazon_license_manager/models/enums/x_amz_target_list_received_licenses.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListReceivedLicensesErrorBody](amazon_license_manager/errors/list_received_licenses_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListReceivedLicensesErrorBody](amazon_license_manager/errors/list_received_licenses_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_received_licenses_for_organization(x_amz_target: XAmzTargetListReceivedLicensesForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListReceivedLicensesForOrganizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the licenses received for all accounts in the organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_received_licenses_for_organization(
    XAmzTargetListReceivedLicensesForOrganization.AWS_LICENSE_MANAGER_LIST_RECEIVED_LICENSES_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReceivedLicensesForOrganizationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_received_licenses_for_organization(
    XAmzTargetListReceivedLicensesForOrganization.AWS_LICENSE_MANAGER_LIST_RECEIVED_LICENSES_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReceivedLicensesForOrganizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListReceivedLicensesForOrganizationOrStr](amazon_license_manager/models/enums/x_amz_target_list_received_licenses_for_organization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListReceivedLicensesForOrganizationErrorBody](amazon_license_manager/errors/list_received_licenses_for_organization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListReceivedLicensesForOrganizationErrorBody](amazon_license_manager/errors/list_received_licenses_for_organization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resource_inventory(x_amz_target: XAmzTargetListResourceInventoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListResourceInventoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists resources managed using Systems Manager inventory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_resource_inventory(
    XAmzTargetListResourceInventory.AWS_LICENSE_MANAGER_LIST_RESOURCE_INVENTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceInventoryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_resource_inventory(
    XAmzTargetListResourceInventory.AWS_LICENSE_MANAGER_LIST_RESOURCE_INVENTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceInventoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListResourceInventoryOrStr](amazon_license_manager/models/enums/x_amz_target_list_resource_inventory.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListResourceInventoryErrorBody](amazon_license_manager/errors/list_resource_inventory_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListResourceInventoryErrorBody](amazon_license_manager/errors/list_resource_inventory_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 424, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags for the specified resource. For more information about tagging support in License Manager, see the TagResource operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AWS_LICENSE_MANAGER_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AWS_LICENSE_MANAGER_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_license_manager/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_license_manager/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_license_manager/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource1(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[LicenseManagerUserSubscriptionsListTagsForResourceResponse, ListTagsForResource1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of tags for the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LicenseManagerUserSubscriptionsListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource1ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LicenseManagerUserSubscriptionsListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource whose tags you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[LicenseManagerUserSubscriptionsListTagsForResourceResponse](amazon_license_manager/models/license_manager_user_subscriptions_list_tags_for_resource_response.py), [ListTagsForResource1ErrorBody](amazon_license_manager/errors/list_tags_for_resource1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[LicenseManagerUserSubscriptionsListTagsForResourceResponse](amazon_license_manager/models/license_manager_user_subscriptions_list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResource1ErrorBody](amazon_license_manager/errors/list_tags_for_resource1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsValidationException](amazon_license_manager/models/license_manager_user_subscriptions_validation_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource_aws_license_manager_operations_api(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[LicenseManagerLinuxSubscriptionsListTagsForResourceResponse, ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the metadata tags that are assigned to the specified Amazon Web Services resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_resource_aws_license_manager_operations_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LicenseManagerLinuxSubscriptionsListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_resource_aws_license_manager_operations_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LicenseManagerLinuxSubscriptionsListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource for which to list metadata tags. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[LicenseManagerLinuxSubscriptionsListTagsForResourceResponse](amazon_license_manager/models/license_manager_linux_subscriptions_list_tags_for_resource_response.py), [ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/list_tags_for_resource_aws_license_manager_operations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[LicenseManagerLinuxSubscriptionsListTagsForResourceResponse](amazon_license_manager/models/license_manager_linux_subscriptions_list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/list_tags_for_resource_aws_license_manager_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerLinuxSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_linux_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_usage_for_license_configuration(x_amz_target: XAmzTargetListUsageForLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUsageForLicenseConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all license usage records for a license configuration, displaying license consumption details by resource at a selected point in time. Use this action to audit the current license consumption for any license inventory and configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_usage_for_license_configuration(
    XAmzTargetListUsageForLicenseConfiguration.AWS_LICENSE_MANAGER_LIST_USAGE_FOR_LICENSE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUsageForLicenseConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_usage_for_license_configuration(
    XAmzTargetListUsageForLicenseConfiguration.AWS_LICENSE_MANAGER_LIST_USAGE_FOR_LICENSE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUsageForLicenseConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListUsageForLicenseConfigurationOrStr](amazon_license_manager/models/enums/x_amz_target_list_usage_for_license_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListUsageForLicenseConfigurationErrorBody](amazon_license_manager/errors/list_usage_for_license_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUsageForLicenseConfigurationErrorBody](amazon_license_manager/errors/list_usage_for_license_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified tags to the specified resource. The following resources support tagging in License Manager: Licenses Grants License configurations Report generators

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource(XAmzTargetTagResource.AWS_LICENSE_MANAGER_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.AWS_LICENSE_MANAGER_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_license_manager/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [TagResourceErrorBody](amazon_license_manager/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_license_manager/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource1(resource_arn: str, *, body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResource1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds tags to a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource1ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource that you want to tag. |
| <code>body</code> | <code>[TagsRequestTagResource](amazon_license_manager/models/tags_request_tag_resource.py) \| [TagsRequestTagResourceDict](amazon_license_manager/models/tags_request_tag_resource.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResource1ErrorBody](amazon_license_manager/errors/tag_resource1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResource1ErrorBody](amazon_license_manager/errors/tag_resource1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsValidationException](amazon_license_manager/models/license_manager_user_subscriptions_validation_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource_aws_license_manager_operations_api(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceAwsLicenseManagerOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add metadata tags to the specified Amazon Web Services resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource_aws_license_manager_operations_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceAwsLicenseManagerOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource_aws_license_manager_operations_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceAwsLicenseManagerOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the Amazon Web Services resource to which to add the specified metadata tags. |
| <code>body</code> | <code>[TagsRequest](amazon_license_manager/models/tags_request.py) \| [TagsRequestDict](amazon_license_manager/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/tag_resource_aws_license_manager_operations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/tag_resource_aws_license_manager_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerLinuxSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_linux_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(XAmzTargetUntagResource.AWS_LICENSE_MANAGER_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AWS_LICENSE_MANAGER_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_license_manager/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_license_manager/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_license_manager/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource1(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResource1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource1("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource1ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource1("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource that you want to remove tags from. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tag keys to remove from the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResource1ErrorBody](amazon_license_manager/errors/untag_resource1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResource1ErrorBody](amazon_license_manager/errors/untag_resource1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource_aws_license_manager_operations_api(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceAwsLicenseManagerOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove one or more metadata tag from the specified Amazon Web Services resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource_aws_license_manager_operations_api(
    "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceAwsLicenseManagerOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource_aws_license_manager_operations_api(
    "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceAwsLicenseManagerOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the Amazon Web Services resource to remove the metadata tags from. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | A list of metadata tag keys to remove from the requested resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/untag_resource_aws_license_manager_operations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/untag_resource_aws_license_manager_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerLinuxSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_linux_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_license_specifications_for_resource(x_amz_target: XAmzTargetUpdateLicenseSpecificationsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLicenseSpecificationsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or removes the specified license configurations for the specified Amazon Web Services resource. You can update the license specifications of AMIs, instances, and hosts. You cannot update the license specifications for launch templates and CloudFormation templates, as they send license configurations to the operation that creates the resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_license_specifications_for_resource(
    XAmzTargetUpdateLicenseSpecificationsForResource.AWS_LICENSE_MANAGER_UPDATE_LICENSE_SPECIFICATIONS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLicenseSpecificationsForResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_license_specifications_for_resource(
    XAmzTargetUpdateLicenseSpecificationsForResource.AWS_LICENSE_MANAGER_UPDATE_LICENSE_SPECIFICATIONS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLicenseSpecificationsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLicenseSpecificationsForResourceOrStr](amazon_license_manager/models/enums/x_amz_target_update_license_specifications_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [UpdateLicenseSpecificationsForResourceErrorBody](amazon_license_manager/errors/update_license_specifications_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLicenseSpecificationsForResourceErrorBody](amazon_license_manager/errors/update_license_specifications_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 412, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_service_settings(x_amz_target: XAmzTargetUpdateServiceSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateServiceSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates License Manager settings for the current Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_service_settings(
    XAmzTargetUpdateServiceSettings.AWS_LICENSE_MANAGER_UPDATE_SERVICE_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceSettingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_service_settings(
    XAmzTargetUpdateServiceSettings.AWS_LICENSE_MANAGER_UPDATE_SERVICE_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateServiceSettingsOrStr](amazon_license_manager/models/enums/x_amz_target_update_service_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [UpdateServiceSettingsErrorBody](amazon_license_manager/errors/update_service_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateServiceSettingsErrorBody](amazon_license_manager/errors/update_service_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 409, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_service_settings_aws_license_manager_operations_api(*, body: SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse, UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the service settings for Linux subscriptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_service_settings_aws_license_manager_operations_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_service_settings_aws_license_manager_operations_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SubscriptionUpdateServiceSettingsRequest](amazon_license_manager/models/subscription_update_service_settings_request.py) \| [SubscriptionUpdateServiceSettingsRequestDict](amazon_license_manager/models/subscription_update_service_settings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse](amazon_license_manager/models/license_manager_linux_subscriptions_update_service_settings_response.py), [UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/update_service_settings_aws_license_manager_operations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse](amazon_license_manager/models/license_manager_linux_subscriptions_update_service_settings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/update_service_settings_aws_license_manager_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ThrottlingException](amazon_license_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SubscriptionApi

> Source: [SubscriptionApi](amazon_license_manager/apis/subscription_api.py)

<details>
<summary><code>def deregister_subscription_provider(*, body: SubscriptionDeregisterSubscriptionProviderRequest | SubscriptionDeregisterSubscriptionProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeregisterSubscriptionProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove a third-party subscription provider from the Bring Your Own License (BYOL) subscriptions registered to your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_api.with_raw_response.deregister_subscription_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterSubscriptionProviderErrorBody
```

**Async**

```python
result = await async_client.subscription_api.with_raw_response.deregister_subscription_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterSubscriptionProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SubscriptionDeregisterSubscriptionProviderRequest](amazon_license_manager/models/subscription_deregister_subscription_provider_request.py) \| [SubscriptionDeregisterSubscriptionProviderRequestDict](amazon_license_manager/models/subscription_deregister_subscription_provider_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;dict&#91;str, Any&#93;, [DeregisterSubscriptionProviderErrorBody](amazon_license_manager/errors/deregister_subscription_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeregisterSubscriptionProviderErrorBody](amazon_license_manager/errors/deregister_subscription_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerLinuxSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_linux_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_registered_subscription_provider(*, body: SubscriptionGetRegisteredSubscriptionProviderRequest | SubscriptionGetRegisteredSubscriptionProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRegisteredSubscriptionProviderResponse, GetRegisteredSubscriptionProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get details for a Bring Your Own License (BYOL) subscription that's registered to your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_api.with_raw_response.get_registered_subscription_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRegisteredSubscriptionProviderResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRegisteredSubscriptionProviderErrorBody
```

**Async**

```python
result = await async_client.subscription_api.with_raw_response.get_registered_subscription_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRegisteredSubscriptionProviderResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRegisteredSubscriptionProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SubscriptionGetRegisteredSubscriptionProviderRequest](amazon_license_manager/models/subscription_get_registered_subscription_provider_request.py) \| [SubscriptionGetRegisteredSubscriptionProviderRequestDict](amazon_license_manager/models/subscription_get_registered_subscription_provider_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[GetRegisteredSubscriptionProviderResponse](amazon_license_manager/models/get_registered_subscription_provider_response.py), [GetRegisteredSubscriptionProviderErrorBody](amazon_license_manager/errors/get_registered_subscription_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRegisteredSubscriptionProviderResponse](amazon_license_manager/models/get_registered_subscription_provider_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRegisteredSubscriptionProviderErrorBody](amazon_license_manager/errors/get_registered_subscription_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerLinuxSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_linux_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_service_settings2(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse, GetServiceSettings2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Linux subscriptions service settings for your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_api.with_raw_response.get_service_settings2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceSettings2ErrorBody
```

**Async**

```python
result = await async_client.subscription_api.with_raw_response.get_service_settings2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceSettings2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse](amazon_license_manager/models/license_manager_linux_subscriptions_get_service_settings_response.py), [GetServiceSettings2ErrorBody](amazon_license_manager/errors/get_service_settings2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse](amazon_license_manager/models/license_manager_linux_subscriptions_get_service_settings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetServiceSettings2ErrorBody](amazon_license_manager/errors/get_service_settings2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ThrottlingException](amazon_license_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_linux_subscription_instances(*, body: SubscriptionListLinuxSubscriptionInstancesRequest | SubscriptionListLinuxSubscriptionInstancesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListLinuxSubscriptionInstancesResponse, ListLinuxSubscriptionInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the running Amazon EC2 instances that were discovered with commercial Linux subscriptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_api.with_raw_response.list_linux_subscription_instances()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLinuxSubscriptionInstancesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLinuxSubscriptionInstancesErrorBody
```

**Async**

```python
result = await async_client.subscription_api.with_raw_response.list_linux_subscription_instances()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLinuxSubscriptionInstancesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLinuxSubscriptionInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SubscriptionListLinuxSubscriptionInstancesRequest](amazon_license_manager/models/subscription_list_linux_subscription_instances_request.py) \| [SubscriptionListLinuxSubscriptionInstancesRequestDict](amazon_license_manager/models/subscription_list_linux_subscription_instances_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[ListLinuxSubscriptionInstancesResponse](amazon_license_manager/models/list_linux_subscription_instances_response.py), [ListLinuxSubscriptionInstancesErrorBody](amazon_license_manager/errors/list_linux_subscription_instances_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListLinuxSubscriptionInstancesResponse](amazon_license_manager/models/list_linux_subscription_instances_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListLinuxSubscriptionInstancesErrorBody](amazon_license_manager/errors/list_linux_subscription_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ThrottlingException](amazon_license_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_linux_subscriptions(*, body: SubscriptionListLinuxSubscriptionsRequest | SubscriptionListLinuxSubscriptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListLinuxSubscriptionsResponse, ListLinuxSubscriptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Linux subscriptions that have been discovered. If you have linked your organization, the returned results will include data aggregated across your accounts in Organizations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_api.with_raw_response.list_linux_subscriptions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLinuxSubscriptionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLinuxSubscriptionsErrorBody
```

**Async**

```python
result = await async_client.subscription_api.with_raw_response.list_linux_subscriptions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLinuxSubscriptionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLinuxSubscriptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SubscriptionListLinuxSubscriptionsRequest](amazon_license_manager/models/subscription_list_linux_subscriptions_request.py) \| [SubscriptionListLinuxSubscriptionsRequestDict](amazon_license_manager/models/subscription_list_linux_subscriptions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[ListLinuxSubscriptionsResponse](amazon_license_manager/models/list_linux_subscriptions_response.py), [ListLinuxSubscriptionsErrorBody](amazon_license_manager/errors/list_linux_subscriptions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListLinuxSubscriptionsResponse](amazon_license_manager/models/list_linux_subscriptions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListLinuxSubscriptionsErrorBody](amazon_license_manager/errors/list_linux_subscriptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ThrottlingException](amazon_license_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_registered_subscription_providers(*, body: SubscriptionListRegisteredSubscriptionProvidersRequest | SubscriptionListRegisteredSubscriptionProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRegisteredSubscriptionProvidersResponse, ListRegisteredSubscriptionProvidersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Bring Your Own License (BYOL) subscription registration resources for your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_api.with_raw_response.list_registered_subscription_providers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRegisteredSubscriptionProvidersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRegisteredSubscriptionProvidersErrorBody
```

**Async**

```python
result = await async_client.subscription_api.with_raw_response.list_registered_subscription_providers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRegisteredSubscriptionProvidersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRegisteredSubscriptionProvidersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SubscriptionListRegisteredSubscriptionProvidersRequest](amazon_license_manager/models/subscription_list_registered_subscription_providers_request.py) \| [SubscriptionListRegisteredSubscriptionProvidersRequestDict](amazon_license_manager/models/subscription_list_registered_subscription_providers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[ListRegisteredSubscriptionProvidersResponse](amazon_license_manager/models/list_registered_subscription_providers_response.py), [ListRegisteredSubscriptionProvidersErrorBody](amazon_license_manager/errors/list_registered_subscription_providers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRegisteredSubscriptionProvidersResponse](amazon_license_manager/models/list_registered_subscription_providers_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRegisteredSubscriptionProvidersErrorBody](amazon_license_manager/errors/list_registered_subscription_providers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ThrottlingException](amazon_license_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_subscription_provider(*, body: SubscriptionRegisterSubscriptionProviderRequest | SubscriptionRegisterSubscriptionProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RegisterSubscriptionProviderResponse, RegisterSubscriptionProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Register the supported third-party subscription provider for your Bring Your Own License (BYOL) subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_api.with_raw_response.register_subscription_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterSubscriptionProviderResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterSubscriptionProviderErrorBody
```

**Async**

```python
result = await async_client.subscription_api.with_raw_response.register_subscription_provider()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterSubscriptionProviderResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterSubscriptionProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SubscriptionRegisterSubscriptionProviderRequest](amazon_license_manager/models/subscription_register_subscription_provider_request.py) \| [SubscriptionRegisterSubscriptionProviderRequestDict](amazon_license_manager/models/subscription_register_subscription_provider_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[RegisterSubscriptionProviderResponse](amazon_license_manager/models/register_subscription_provider_response.py), [RegisterSubscriptionProviderErrorBody](amazon_license_manager/errors/register_subscription_provider_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RegisterSubscriptionProviderResponse](amazon_license_manager/models/register_subscription_provider_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RegisterSubscriptionProviderErrorBody](amazon_license_manager/errors/register_subscription_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ThrottlingException](amazon_license_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_service_settings2(*, body: SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse, UpdateServiceSettings2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the service settings for Linux subscriptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_api.with_raw_response.update_service_settings2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceSettings2ErrorBody
```

**Async**

```python
result = await async_client.subscription_api.with_raw_response.update_service_settings2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceSettings2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SubscriptionUpdateServiceSettingsRequest](amazon_license_manager/models/subscription_update_service_settings_request.py) \| [SubscriptionUpdateServiceSettingsRequestDict](amazon_license_manager/models/subscription_update_service_settings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse](amazon_license_manager/models/license_manager_linux_subscriptions_update_service_settings_response.py), [UpdateServiceSettings2ErrorBody](amazon_license_manager/errors/update_service_settings2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse](amazon_license_manager/models/license_manager_linux_subscriptions_update_service_settings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateServiceSettings2ErrorBody](amazon_license_manager/errors/update_service_settings2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ThrottlingException](amazon_license_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_license_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Token

> Source: [Token](amazon_license_manager/apis/token.py)

<details>
<summary><code>def create_token(x_amz_target: XAmzTargetAwsLicenseManagerTokenApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a long-lived token. A refresh token is a JWT token used to get an access token. With an access token, you can call AssumeRoleWithWebIdentity to get role credentials that you can use to call License Manager to manage the specified license.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.token.with_raw_response.create_token(
    XAmzTargetAwsLicenseManagerTokenApi.AWS_LICENSE_MANAGER_CREATE_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTokenErrorBody
```

**Async**

```python
result = await async_client.token.with_raw_response.create_token(
    XAmzTargetAwsLicenseManagerTokenApi.AWS_LICENSE_MANAGER_CREATE_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsLicenseManagerTokenApiOrStr](amazon_license_manager/models/enums/x_amz_target_aws_license_manager_token_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [CreateTokenErrorBody](amazon_license_manager/errors/create_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTokenErrorBody](amazon_license_manager/errors/create_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_token(x_amz_target: XAmzTargetDeleteTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified token. Must be called in the license home Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.token.with_raw_response.delete_token(XAmzTargetDeleteToken.AWS_LICENSE_MANAGER_DELETE_TOKEN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTokenErrorBody
```

**Async**

```python
result = await async_client.token.with_raw_response.delete_token(XAmzTargetDeleteToken.AWS_LICENSE_MANAGER_DELETE_TOKEN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTokenOrStr](amazon_license_manager/models/enums/x_amz_target_delete_token.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [DeleteTokenErrorBody](amazon_license_manager/errors/delete_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTokenErrorBody](amazon_license_manager/errors/delete_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tokens(x_amz_target: XAmzTargetListTokensOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTokensErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your tokens.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.token.with_raw_response.list_tokens(XAmzTargetListTokens.AWS_LICENSE_MANAGER_LIST_TOKENS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTokensErrorBody
```

**Async**

```python
result = await async_client.token.with_raw_response.list_tokens(XAmzTargetListTokens.AWS_LICENSE_MANAGER_LIST_TOKENS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTokensErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTokensOrStr](amazon_license_manager/models/enums/x_amz_target_list_tokens.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;None, [ListTokensErrorBody](amazon_license_manager/errors/list_tokens_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTokensErrorBody](amazon_license_manager/errors/list_tokens_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_license_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## User

> Source: [User](amazon_license_manager/apis/user.py)

<details>
<summary><code>def associate_user(*, body: UserAssociateUserRequest | UserAssociateUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateUserResponse, AssociateUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the user to an EC2 instance to utilize user-based subscriptions. Your estimated bill for charges on the number of users and related costs will take 48 hours to appear for billing periods that haven't closed (marked as Pending billing status) in Amazon Web Services Billing. For more information, see Viewing your monthly charges in the Amazon Web Services Billing User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.associate_user()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateUserResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateUserErrorBody
```

**Async**

```python
result = await async_client.user.with_raw_response.associate_user()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateUserResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UserAssociateUserRequest](amazon_license_manager/models/user_associate_user_request.py) \| [UserAssociateUserRequestDict](amazon_license_manager/models/user_associate_user_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[AssociateUserResponse](amazon_license_manager/models/associate_user_response.py), [AssociateUserErrorBody](amazon_license_manager/errors/associate_user_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateUserResponse](amazon_license_manager/models/associate_user_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateUserErrorBody](amazon_license_manager/errors/associate_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[LicenseManagerUserSubscriptionsConflictException](amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_user(*, body: UserDisassociateUserRequest | UserDisassociateUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateUserResponse, DisassociateUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates the user from an EC2 instance providing user-based subscriptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.disassociate_user()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateUserResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateUserErrorBody
```

**Async**

```python
result = await async_client.user.with_raw_response.disassociate_user()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateUserResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UserDisassociateUserRequest](amazon_license_manager/models/user_disassociate_user_request.py) \| [UserDisassociateUserRequestDict](amazon_license_manager/models/user_disassociate_user_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[DisassociateUserResponse](amazon_license_manager/models/disassociate_user_response.py), [DisassociateUserErrorBody](amazon_license_manager/errors/disassociate_user_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateUserResponse](amazon_license_manager/models/disassociate_user_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateUserErrorBody](amazon_license_manager/errors/disassociate_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[LicenseManagerUserSubscriptionsConflictException](amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_product_subscriptions(*, body: UserListProductSubscriptionsRequest | UserListProductSubscriptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProductSubscriptionsResponse, ListProductSubscriptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the user-based subscription products available from an identity provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.list_product_subscriptions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProductSubscriptionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProductSubscriptionsErrorBody
```

**Async**

```python
result = await async_client.user.with_raw_response.list_product_subscriptions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProductSubscriptionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProductSubscriptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UserListProductSubscriptionsRequest](amazon_license_manager/models/user_list_product_subscriptions_request.py) \| [UserListProductSubscriptionsRequestDict](amazon_license_manager/models/user_list_product_subscriptions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[ListProductSubscriptionsResponse](amazon_license_manager/models/list_product_subscriptions_response.py), [ListProductSubscriptionsErrorBody](amazon_license_manager/errors/list_product_subscriptions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProductSubscriptionsResponse](amazon_license_manager/models/list_product_subscriptions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProductSubscriptionsErrorBody](amazon_license_manager/errors/list_product_subscriptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[LicenseManagerUserSubscriptionsConflictException](amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_user_associations(*, body: UserListUserAssociationsRequest | UserListUserAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListUserAssociationsResponse, ListUserAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists user associations for an identity provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.list_user_associations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListUserAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserAssociationsErrorBody
```

**Async**

```python
result = await async_client.user.with_raw_response.list_user_associations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListUserAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UserListUserAssociationsRequest](amazon_license_manager/models/user_list_user_associations_request.py) \| [UserListUserAssociationsRequestDict](amazon_license_manager/models/user_list_user_associations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[ListUserAssociationsResponse](amazon_license_manager/models/list_user_associations_response.py), [ListUserAssociationsErrorBody](amazon_license_manager/errors/list_user_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListUserAssociationsResponse](amazon_license_manager/models/list_user_associations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListUserAssociationsErrorBody](amazon_license_manager/errors/list_user_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[LicenseManagerUserSubscriptionsConflictException](amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_product_subscription(*, body: UserStartProductSubscriptionRequest | UserStartProductSubscriptionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartProductSubscriptionResponse, StartProductSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a product subscription for a user with the specified identity provider. Your estimated bill for charges on the number of users and related costs will take 48 hours to appear for billing periods that haven't closed (marked as Pending billing status) in Amazon Web Services Billing. For more information, see Viewing your monthly charges in the Amazon Web Services Billing User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.start_product_subscription()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartProductSubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartProductSubscriptionErrorBody
```

**Async**

```python
result = await async_client.user.with_raw_response.start_product_subscription()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartProductSubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartProductSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UserStartProductSubscriptionRequest](amazon_license_manager/models/user_start_product_subscription_request.py) \| [UserStartProductSubscriptionRequestDict](amazon_license_manager/models/user_start_product_subscription_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[StartProductSubscriptionResponse](amazon_license_manager/models/start_product_subscription_response.py), [StartProductSubscriptionErrorBody](amazon_license_manager/errors/start_product_subscription_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartProductSubscriptionResponse](amazon_license_manager/models/start_product_subscription_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartProductSubscriptionErrorBody](amazon_license_manager/errors/start_product_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[LicenseManagerUserSubscriptionsConflictException](amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_product_subscription(*, body: UserStopProductSubscriptionRequest | UserStopProductSubscriptionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopProductSubscriptionResponse, StopProductSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a product subscription for a user with the specified identity provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.stop_product_subscription()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopProductSubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopProductSubscriptionErrorBody
```

**Async**

```python
result = await async_client.user.with_raw_response.stop_product_subscription()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopProductSubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopProductSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UserStopProductSubscriptionRequest](amazon_license_manager/models/user_stop_product_subscription_request.py) \| [UserStopProductSubscriptionRequestDict](amazon_license_manager/models/user_stop_product_subscription_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_license_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_license_manager/core/results.py)&#91;[StopProductSubscriptionResponse](amazon_license_manager/models/stop_product_subscription_response.py), [StopProductSubscriptionErrorBody](amazon_license_manager/errors/stop_product_subscription_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopProductSubscriptionResponse](amazon_license_manager/models/stop_product_subscription_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopProductSubscriptionErrorBody](amazon_license_manager/errors/stop_product_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[LicenseManagerUserSubscriptionsAccessDeniedException](amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py)</code> |
| 404 | <code>[LicenseManagerUserSubscriptionsResourceNotFoundException](amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py)</code> |
| 500 | <code>[LicenseManagerUserSubscriptionsConflictException](amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_license_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

