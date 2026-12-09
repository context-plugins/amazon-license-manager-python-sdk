# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonLicenseManagerClient](amazon_license_manager/client.py)

## GrantApi

> Source: [GrantApi](amazon_license_manager/apis/grant_api.py)

<details>
<summary><code>def accept_grant(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.grant_api.accept_grant(XAmzTarget.AWS_LICENSE_MANAGER_ACCEPT_GRANT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptGrantErrorBody
```

**Async**

```python
try:
    await async_client.grant_api.accept_grant(XAmzTarget.AWS_LICENSE_MANAGER_ACCEPT_GRANT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptGrantErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[AcceptGrantErrorBody](amazon_license_manager/errors/accept_grant_error.py)&#93;</code>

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
<summary><code>def create_grant(x_amz_target: XAmzTargetCreateGrantOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.grant_api.create_grant(XAmzTargetCreateGrant.AWS_LICENSE_MANAGER_CREATE_GRANT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGrantErrorBody
```

**Async**

```python
try:
    await async_client.grant_api.create_grant(XAmzTargetCreateGrant.AWS_LICENSE_MANAGER_CREATE_GRANT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGrantErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CreateGrantErrorBody](amazon_license_manager/errors/create_grant_error.py)&#93;</code>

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
<summary><code>def delete_grant(x_amz_target: XAmzTargetDeleteGrantOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.grant_api.delete_grant(XAmzTargetDeleteGrant.AWS_LICENSE_MANAGER_DELETE_GRANT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGrantErrorBody
```

**Async**

```python
try:
    await async_client.grant_api.delete_grant(XAmzTargetDeleteGrant.AWS_LICENSE_MANAGER_DELETE_GRANT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGrantErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[DeleteGrantErrorBody](amazon_license_manager/errors/delete_grant_error.py)&#93;</code>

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
<summary><code>def get_grant(x_amz_target: XAmzTargetGetGrantOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.grant_api.get_grant(XAmzTargetGetGrant.AWS_LICENSE_MANAGER_GET_GRANT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGrantErrorBody
```

**Async**

```python
try:
    await async_client.grant_api.get_grant(XAmzTargetGetGrant.AWS_LICENSE_MANAGER_GET_GRANT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGrantErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[GetGrantErrorBody](amazon_license_manager/errors/get_grant_error.py)&#93;</code>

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
<summary><code>def reject_grant(x_amz_target: XAmzTargetRejectGrantOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.grant_api.reject_grant(XAmzTargetRejectGrant.AWS_LICENSE_MANAGER_REJECT_GRANT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RejectGrantErrorBody
```

**Async**

```python
try:
    await async_client.grant_api.reject_grant(XAmzTargetRejectGrant.AWS_LICENSE_MANAGER_REJECT_GRANT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RejectGrantErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[RejectGrantErrorBody](amazon_license_manager/errors/reject_grant_error.py)&#93;</code>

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
<summary><code>def deregister_identity_provider(*, body: IdentityProviderDeregisterIdentityProviderRequest | IdentityProviderDeregisterIdentityProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeregisterIdentityProviderResponse</code></summary>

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
try:
    response = client.identity_provider_api.deregister_identity_provider()
    # TODO: Handle 'response' of type DeregisterIdentityProviderResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterIdentityProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.identity_provider_api.deregister_identity_provider()
    # TODO: Handle 'response' of type DeregisterIdentityProviderResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterIdentityProviderErrorBody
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

**OnSuccess**: <code>[DeregisterIdentityProviderResponse](amazon_license_manager/models/deregister_identity_provider_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[DeregisterIdentityProviderErrorBody](amazon_license_manager/errors/deregister_identity_provider_error.py)&#93;</code>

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
<summary><code>def list_identity_providers(*, body: IdentityProviderListIdentityProvidersRequest | IdentityProviderListIdentityProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListIdentityProvidersResponse</code></summary>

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
try:
    response = client.identity_provider_api.list_identity_providers()
    # TODO: Handle 'response' of type ListIdentityProvidersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdentityProvidersErrorBody
```

**Async**

```python
try:
    response = await async_client.identity_provider_api.list_identity_providers()
    # TODO: Handle 'response' of type ListIdentityProvidersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdentityProvidersErrorBody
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

**OnSuccess**: <code>[ListIdentityProvidersResponse](amazon_license_manager/models/list_identity_providers_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListIdentityProvidersErrorBody](amazon_license_manager/errors/list_identity_providers_error.py)&#93;</code>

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
<summary><code>def register_identity_provider(*, body: IdentityProviderRegisterIdentityProviderRequest | IdentityProviderRegisterIdentityProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RegisterIdentityProviderResponse</code></summary>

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
try:
    response = client.identity_provider_api.register_identity_provider()
    # TODO: Handle 'response' of type RegisterIdentityProviderResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterIdentityProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.identity_provider_api.register_identity_provider()
    # TODO: Handle 'response' of type RegisterIdentityProviderResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterIdentityProviderErrorBody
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

**OnSuccess**: <code>[RegisterIdentityProviderResponse](amazon_license_manager/models/register_identity_provider_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[RegisterIdentityProviderErrorBody](amazon_license_manager/errors/register_identity_provider_error.py)&#93;</code>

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
<summary><code>def update_identity_provider_settings(*, body: IdentityProviderUpdateIdentityProviderSettingsRequest | IdentityProviderUpdateIdentityProviderSettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateIdentityProviderSettingsResponse</code></summary>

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
try:
    response = client.identity_provider_api.update_identity_provider_settings()
    # TODO: Handle 'response' of type UpdateIdentityProviderSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIdentityProviderSettingsErrorBody
```

**Async**

```python
try:
    response = await async_client.identity_provider_api.update_identity_provider_settings()
    # TODO: Handle 'response' of type UpdateIdentityProviderSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIdentityProviderSettingsErrorBody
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

**OnSuccess**: <code>[UpdateIdentityProviderSettingsResponse](amazon_license_manager/models/update_identity_provider_settings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[UpdateIdentityProviderSettingsErrorBody](amazon_license_manager/errors/update_identity_provider_settings_error.py)&#93;</code>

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
<summary><code>def create_license(x_amz_target: XAmzTargetAwsLicenseManagerLicenseApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_api.create_license(XAmzTargetAwsLicenseManagerLicenseApi.AWS_LICENSE_MANAGER_CREATE_LICENSE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseErrorBody
```

**Async**

```python
try:
    await async_client.license_api.create_license(
        XAmzTargetAwsLicenseManagerLicenseApi.AWS_LICENSE_MANAGER_CREATE_LICENSE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CreateLicenseErrorBody](amazon_license_manager/errors/create_license_error.py)&#93;</code>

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
<summary><code>def delete_license(x_amz_target: XAmzTargetDeleteLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_api.delete_license(XAmzTargetDeleteLicense.AWS_LICENSE_MANAGER_DELETE_LICENSE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseErrorBody
```

**Async**

```python
try:
    await async_client.license_api.delete_license(XAmzTargetDeleteLicense.AWS_LICENSE_MANAGER_DELETE_LICENSE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[DeleteLicenseErrorBody](amazon_license_manager/errors/delete_license_error.py)&#93;</code>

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
<summary><code>def get_license(x_amz_target: XAmzTargetGetLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_api.get_license(XAmzTargetGetLicense.AWS_LICENSE_MANAGER_GET_LICENSE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseErrorBody
```

**Async**

```python
try:
    await async_client.license_api.get_license(XAmzTargetGetLicense.AWS_LICENSE_MANAGER_GET_LICENSE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[GetLicenseErrorBody](amazon_license_manager/errors/get_license_error.py)&#93;</code>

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
<summary><code>def list_licenses(x_amz_target: XAmzTargetListLicensesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_api.list_licenses(XAmzTargetListLicenses.AWS_LICENSE_MANAGER_LIST_LICENSES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicensesErrorBody
```

**Async**

```python
try:
    await async_client.license_api.list_licenses(XAmzTargetListLicenses.AWS_LICENSE_MANAGER_LIST_LICENSES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicensesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListLicensesErrorBody](amazon_license_manager/errors/list_licenses_error.py)&#93;</code>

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
<summary><code>def create_license_asset_group(x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_asset_group_api.create_license_asset_group(
        XAmzTargetAwsLicenseManagerLicenseAssetGroupApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_ASSET_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseAssetGroupErrorBody
```

**Async**

```python
try:
    await async_client.license_asset_group_api.create_license_asset_group(
        XAmzTargetAwsLicenseManagerLicenseAssetGroupApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_ASSET_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseAssetGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CreateLicenseAssetGroupErrorBody](amazon_license_manager/errors/create_license_asset_group_error.py)&#93;</code>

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
<summary><code>def delete_license_asset_group(x_amz_target: XAmzTargetDeleteLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_asset_group_api.delete_license_asset_group(
        XAmzTargetDeleteLicenseAssetGroup.AWS_LICENSE_MANAGER_DELETE_LICENSE_ASSET_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseAssetGroupErrorBody
```

**Async**

```python
try:
    await async_client.license_asset_group_api.delete_license_asset_group(
        XAmzTargetDeleteLicenseAssetGroup.AWS_LICENSE_MANAGER_DELETE_LICENSE_ASSET_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseAssetGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[DeleteLicenseAssetGroupErrorBody](amazon_license_manager/errors/delete_license_asset_group_error.py)&#93;</code>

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
<summary><code>def get_license_asset_group(x_amz_target: XAmzTargetGetLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_asset_group_api.get_license_asset_group(
        XAmzTargetGetLicenseAssetGroup.AWS_LICENSE_MANAGER_GET_LICENSE_ASSET_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseAssetGroupErrorBody
```

**Async**

```python
try:
    await async_client.license_asset_group_api.get_license_asset_group(
        XAmzTargetGetLicenseAssetGroup.AWS_LICENSE_MANAGER_GET_LICENSE_ASSET_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseAssetGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[GetLicenseAssetGroupErrorBody](amazon_license_manager/errors/get_license_asset_group_error.py)&#93;</code>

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
<summary><code>def list_license_asset_groups(x_amz_target: XAmzTargetListLicenseAssetGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_asset_group_api.list_license_asset_groups(
        XAmzTargetListLicenseAssetGroups.AWS_LICENSE_MANAGER_LIST_LICENSE_ASSET_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseAssetGroupsErrorBody
```

**Async**

```python
try:
    await async_client.license_asset_group_api.list_license_asset_groups(
        XAmzTargetListLicenseAssetGroups.AWS_LICENSE_MANAGER_LIST_LICENSE_ASSET_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseAssetGroupsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListLicenseAssetGroupsErrorBody](amazon_license_manager/errors/list_license_asset_groups_error.py)&#93;</code>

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
<summary><code>def update_license_asset_group(x_amz_target: XAmzTargetUpdateLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_asset_group_api.update_license_asset_group(
        XAmzTargetUpdateLicenseAssetGroup.AWS_LICENSE_MANAGER_UPDATE_LICENSE_ASSET_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLicenseAssetGroupErrorBody
```

**Async**

```python
try:
    await async_client.license_asset_group_api.update_license_asset_group(
        XAmzTargetUpdateLicenseAssetGroup.AWS_LICENSE_MANAGER_UPDATE_LICENSE_ASSET_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLicenseAssetGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[UpdateLicenseAssetGroupErrorBody](amazon_license_manager/errors/update_license_asset_group_error.py)&#93;</code>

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
<summary><code>def create_license_asset_ruleset(x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetRulesetApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_asset_ruleset_api.create_license_asset_ruleset(
        XAmzTargetAwsLicenseManagerLicenseAssetRulesetApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_ASSET_RULESET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseAssetRulesetErrorBody
```

**Async**

```python
try:
    await async_client.license_asset_ruleset_api.create_license_asset_ruleset(
        XAmzTargetAwsLicenseManagerLicenseAssetRulesetApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_ASSET_RULESET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseAssetRulesetErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CreateLicenseAssetRulesetErrorBody](amazon_license_manager/errors/create_license_asset_ruleset_error.py)&#93;</code>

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
<summary><code>def delete_license_asset_ruleset(x_amz_target: XAmzTargetDeleteLicenseAssetRulesetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_asset_ruleset_api.delete_license_asset_ruleset(
        XAmzTargetDeleteLicenseAssetRuleset.AWS_LICENSE_MANAGER_DELETE_LICENSE_ASSET_RULESET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseAssetRulesetErrorBody
```

**Async**

```python
try:
    await async_client.license_asset_ruleset_api.delete_license_asset_ruleset(
        XAmzTargetDeleteLicenseAssetRuleset.AWS_LICENSE_MANAGER_DELETE_LICENSE_ASSET_RULESET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseAssetRulesetErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[DeleteLicenseAssetRulesetErrorBody](amazon_license_manager/errors/delete_license_asset_ruleset_error.py)&#93;</code>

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
<summary><code>def get_license_asset_ruleset(x_amz_target: XAmzTargetGetLicenseAssetRulesetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_asset_ruleset_api.get_license_asset_ruleset(
        XAmzTargetGetLicenseAssetRuleset.AWS_LICENSE_MANAGER_GET_LICENSE_ASSET_RULESET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseAssetRulesetErrorBody
```

**Async**

```python
try:
    await async_client.license_asset_ruleset_api.get_license_asset_ruleset(
        XAmzTargetGetLicenseAssetRuleset.AWS_LICENSE_MANAGER_GET_LICENSE_ASSET_RULESET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseAssetRulesetErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[GetLicenseAssetRulesetErrorBody](amazon_license_manager/errors/get_license_asset_ruleset_error.py)&#93;</code>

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
<summary><code>def list_license_asset_rulesets(x_amz_target: XAmzTargetListLicenseAssetRulesetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_asset_ruleset_api.list_license_asset_rulesets(
        XAmzTargetListLicenseAssetRulesets.AWS_LICENSE_MANAGER_LIST_LICENSE_ASSET_RULESETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseAssetRulesetsErrorBody
```

**Async**

```python
try:
    await async_client.license_asset_ruleset_api.list_license_asset_rulesets(
        XAmzTargetListLicenseAssetRulesets.AWS_LICENSE_MANAGER_LIST_LICENSE_ASSET_RULESETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseAssetRulesetsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListLicenseAssetRulesetsErrorBody](amazon_license_manager/errors/list_license_asset_rulesets_error.py)&#93;</code>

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
<summary><code>def update_license_asset_ruleset(x_amz_target: XAmzTargetUpdateLicenseAssetRulesetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_asset_ruleset_api.update_license_asset_ruleset(
        XAmzTargetUpdateLicenseAssetRuleset.AWS_LICENSE_MANAGER_UPDATE_LICENSE_ASSET_RULESET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLicenseAssetRulesetErrorBody
```

**Async**

```python
try:
    await async_client.license_asset_ruleset_api.update_license_asset_ruleset(
        XAmzTargetUpdateLicenseAssetRuleset.AWS_LICENSE_MANAGER_UPDATE_LICENSE_ASSET_RULESET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLicenseAssetRulesetErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[UpdateLicenseAssetRulesetErrorBody](amazon_license_manager/errors/update_license_asset_ruleset_error.py)&#93;</code>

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
<summary><code>def create_license_configuration(x_amz_target: XAmzTargetAwsLicenseManagerLicenseConfigurationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_configurations.create_license_configuration(
        XAmzTargetAwsLicenseManagerLicenseConfigurationsApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.license_configurations.create_license_configuration(
        XAmzTargetAwsLicenseManagerLicenseConfigurationsApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CreateLicenseConfigurationErrorBody](amazon_license_manager/errors/create_license_configuration_error.py)&#93;</code>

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
<summary><code>def delete_license_configuration(x_amz_target: XAmzTargetDeleteLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_configurations.delete_license_configuration(
        XAmzTargetDeleteLicenseConfiguration.AWS_LICENSE_MANAGER_DELETE_LICENSE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.license_configurations.delete_license_configuration(
        XAmzTargetDeleteLicenseConfiguration.AWS_LICENSE_MANAGER_DELETE_LICENSE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[DeleteLicenseConfigurationErrorBody](amazon_license_manager/errors/delete_license_configuration_error.py)&#93;</code>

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
<summary><code>def get_license_configuration(x_amz_target: XAmzTargetGetLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_configurations.get_license_configuration(
        XAmzTargetGetLicenseConfiguration.AWS_LICENSE_MANAGER_GET_LICENSE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.license_configurations.get_license_configuration(
        XAmzTargetGetLicenseConfiguration.AWS_LICENSE_MANAGER_GET_LICENSE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[GetLicenseConfigurationErrorBody](amazon_license_manager/errors/get_license_configuration_error.py)&#93;</code>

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
<summary><code>def list_license_configurations(x_amz_target: XAmzTargetListLicenseConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_configurations.list_license_configurations(
        XAmzTargetListLicenseConfigurations.AWS_LICENSE_MANAGER_LIST_LICENSE_CONFIGURATIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseConfigurationsErrorBody
```

**Async**

```python
try:
    await async_client.license_configurations.list_license_configurations(
        XAmzTargetListLicenseConfigurations.AWS_LICENSE_MANAGER_LIST_LICENSE_CONFIGURATIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseConfigurationsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListLicenseConfigurationsErrorBody](amazon_license_manager/errors/list_license_configurations_error.py)&#93;</code>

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
<summary><code>def list_license_configurations_for_organization(x_amz_target: XAmzTargetListLicenseConfigurationsForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_configurations.list_license_configurations_for_organization(
        XAmzTargetListLicenseConfigurationsForOrganization.AWS_LICENSE_MANAGER_LIST_LICENSE_CONFIGURATIONS_FOR_ORGANIZATION,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseConfigurationsForOrganizationErrorBody
```

**Async**

```python
try:
    await async_client.license_configurations.list_license_configurations_for_organization(
        XAmzTargetListLicenseConfigurationsForOrganization.AWS_LICENSE_MANAGER_LIST_LICENSE_CONFIGURATIONS_FOR_ORGANIZATION,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseConfigurationsForOrganizationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListLicenseConfigurationsForOrganizationErrorBody](amazon_license_manager/errors/list_license_configurations_for_organization_error.py)&#93;</code>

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
<summary><code>def update_license_configuration(x_amz_target: XAmzTargetUpdateLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_configurations.update_license_configuration(
        XAmzTargetUpdateLicenseConfiguration.AWS_LICENSE_MANAGER_UPDATE_LICENSE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLicenseConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.license_configurations.update_license_configuration(
        XAmzTargetUpdateLicenseConfiguration.AWS_LICENSE_MANAGER_UPDATE_LICENSE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLicenseConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[UpdateLicenseConfigurationErrorBody](amazon_license_manager/errors/update_license_configuration_error.py)&#93;</code>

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
<summary><code>def create_license_conversion_task_for_resource(x_amz_target: XAmzTargetAwsLicenseManagerLicenseConversionTaskApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_conversion_task_api.create_license_conversion_task_for_resource(
        XAmzTargetAwsLicenseManagerLicenseConversionTaskApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_CONVERSION_TASK_FOR_RESOURCE,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseConversionTaskForResourceErrorBody
```

**Async**

```python
try:
    await async_client.license_conversion_task_api.create_license_conversion_task_for_resource(
        XAmzTargetAwsLicenseManagerLicenseConversionTaskApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_CONVERSION_TASK_FOR_RESOURCE,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseConversionTaskForResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CreateLicenseConversionTaskForResourceErrorBody](amazon_license_manager/errors/create_license_conversion_task_for_resource_error.py)&#93;</code>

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
<summary><code>def get_license_conversion_task(x_amz_target: XAmzTargetGetLicenseConversionTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_conversion_task_api.get_license_conversion_task(
        XAmzTargetGetLicenseConversionTask.AWS_LICENSE_MANAGER_GET_LICENSE_CONVERSION_TASK
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseConversionTaskErrorBody
```

**Async**

```python
try:
    await async_client.license_conversion_task_api.get_license_conversion_task(
        XAmzTargetGetLicenseConversionTask.AWS_LICENSE_MANAGER_GET_LICENSE_CONVERSION_TASK
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseConversionTaskErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[GetLicenseConversionTaskErrorBody](amazon_license_manager/errors/get_license_conversion_task_error.py)&#93;</code>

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
<summary><code>def list_license_conversion_tasks(x_amz_target: XAmzTargetListLicenseConversionTasksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_conversion_task_api.list_license_conversion_tasks(
        XAmzTargetListLicenseConversionTasks.AWS_LICENSE_MANAGER_LIST_LICENSE_CONVERSION_TASKS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseConversionTasksErrorBody
```

**Async**

```python
try:
    await async_client.license_conversion_task_api.list_license_conversion_tasks(
        XAmzTargetListLicenseConversionTasks.AWS_LICENSE_MANAGER_LIST_LICENSE_CONVERSION_TASKS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseConversionTasksErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListLicenseConversionTasksErrorBody](amazon_license_manager/errors/list_license_conversion_tasks_error.py)&#93;</code>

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
<summary><code>def create_license_manager_report_generator(x_amz_target: XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_manager_report_generator.create_license_manager_report_generator(
        XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_MANAGER_REPORT_GENERATOR,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseManagerReportGeneratorErrorBody
```

**Async**

```python
try:
    await async_client.license_manager_report_generator.create_license_manager_report_generator(
        XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApi.AWS_LICENSE_MANAGER_CREATE_LICENSE_MANAGER_REPORT_GENERATOR,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseManagerReportGeneratorErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CreateLicenseManagerReportGeneratorErrorBody](amazon_license_manager/errors/create_license_manager_report_generator_error.py)&#93;</code>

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
<summary><code>def delete_license_manager_report_generator(x_amz_target: XAmzTargetDeleteLicenseManagerReportGeneratorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_manager_report_generator.delete_license_manager_report_generator(
        XAmzTargetDeleteLicenseManagerReportGenerator.AWS_LICENSE_MANAGER_DELETE_LICENSE_MANAGER_REPORT_GENERATOR
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseManagerReportGeneratorErrorBody
```

**Async**

```python
try:
    await async_client.license_manager_report_generator.delete_license_manager_report_generator(
        XAmzTargetDeleteLicenseManagerReportGenerator.AWS_LICENSE_MANAGER_DELETE_LICENSE_MANAGER_REPORT_GENERATOR
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseManagerReportGeneratorErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[DeleteLicenseManagerReportGeneratorErrorBody](amazon_license_manager/errors/delete_license_manager_report_generator_error.py)&#93;</code>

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
<summary><code>def get_license_manager_report_generator(x_amz_target: XAmzTargetGetLicenseManagerReportGeneratorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_manager_report_generator.get_license_manager_report_generator(
        XAmzTargetGetLicenseManagerReportGenerator.AWS_LICENSE_MANAGER_GET_LICENSE_MANAGER_REPORT_GENERATOR
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseManagerReportGeneratorErrorBody
```

**Async**

```python
try:
    await async_client.license_manager_report_generator.get_license_manager_report_generator(
        XAmzTargetGetLicenseManagerReportGenerator.AWS_LICENSE_MANAGER_GET_LICENSE_MANAGER_REPORT_GENERATOR
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseManagerReportGeneratorErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[GetLicenseManagerReportGeneratorErrorBody](amazon_license_manager/errors/get_license_manager_report_generator_error.py)&#93;</code>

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
<summary><code>def list_license_manager_report_generators(x_amz_target: XAmzTargetListLicenseManagerReportGeneratorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_manager_report_generator.list_license_manager_report_generators(
        XAmzTargetListLicenseManagerReportGenerators.AWS_LICENSE_MANAGER_LIST_LICENSE_MANAGER_REPORT_GENERATORS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseManagerReportGeneratorsErrorBody
```

**Async**

```python
try:
    await async_client.license_manager_report_generator.list_license_manager_report_generators(
        XAmzTargetListLicenseManagerReportGenerators.AWS_LICENSE_MANAGER_LIST_LICENSE_MANAGER_REPORT_GENERATORS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseManagerReportGeneratorsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListLicenseManagerReportGeneratorsErrorBody](amazon_license_manager/errors/list_license_manager_report_generators_error.py)&#93;</code>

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
<summary><code>def update_license_manager_report_generator(x_amz_target: XAmzTargetUpdateLicenseManagerReportGeneratorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.license_manager_report_generator.update_license_manager_report_generator(
        XAmzTargetUpdateLicenseManagerReportGenerator.AWS_LICENSE_MANAGER_UPDATE_LICENSE_MANAGER_REPORT_GENERATOR
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLicenseManagerReportGeneratorErrorBody
```

**Async**

```python
try:
    await async_client.license_manager_report_generator.update_license_manager_report_generator(
        XAmzTargetUpdateLicenseManagerReportGenerator.AWS_LICENSE_MANAGER_UPDATE_LICENSE_MANAGER_REPORT_GENERATOR
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLicenseManagerReportGeneratorErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[UpdateLicenseManagerReportGeneratorErrorBody](amazon_license_manager/errors/update_license_manager_report_generator_error.py)&#93;</code>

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
<summary><code>def create_license_server_endpoint(*, body: LicenseServerCreateLicenseServerEndpointRequest | LicenseServerCreateLicenseServerEndpointRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateLicenseServerEndpointResponse</code></summary>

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
try:
    response = client.license_server_api.create_license_server_endpoint()
    # TODO: Handle 'response' of type CreateLicenseServerEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseServerEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.license_server_api.create_license_server_endpoint()
    # TODO: Handle 'response' of type CreateLicenseServerEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseServerEndpointErrorBody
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

**OnSuccess**: <code>[CreateLicenseServerEndpointResponse](amazon_license_manager/models/create_license_server_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CreateLicenseServerEndpointErrorBody](amazon_license_manager/errors/create_license_server_endpoint_error.py)&#93;</code>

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
<summary><code>def delete_license_server_endpoint(*, body: LicenseServerDeleteLicenseServerEndpointRequest | LicenseServerDeleteLicenseServerEndpointRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteLicenseServerEndpointResponse</code></summary>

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
try:
    response = client.license_server_api.delete_license_server_endpoint()
    # TODO: Handle 'response' of type DeleteLicenseServerEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseServerEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.license_server_api.delete_license_server_endpoint()
    # TODO: Handle 'response' of type DeleteLicenseServerEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLicenseServerEndpointErrorBody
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

**OnSuccess**: <code>[DeleteLicenseServerEndpointResponse](amazon_license_manager/models/delete_license_server_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[DeleteLicenseServerEndpointErrorBody](amazon_license_manager/errors/delete_license_server_endpoint_error.py)&#93;</code>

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
<summary><code>def list_license_server_endpoints(*, body: LicenseServerListLicenseServerEndpointsRequest | LicenseServerListLicenseServerEndpointsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListLicenseServerEndpointsResponse</code></summary>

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
try:
    response = client.license_server_api.list_license_server_endpoints()
    # TODO: Handle 'response' of type ListLicenseServerEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseServerEndpointsErrorBody
```

**Async**

```python
try:
    response = await async_client.license_server_api.list_license_server_endpoints()
    # TODO: Handle 'response' of type ListLicenseServerEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseServerEndpointsErrorBody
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

**OnSuccess**: <code>[ListLicenseServerEndpointsResponse](amazon_license_manager/models/list_license_server_endpoints_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListLicenseServerEndpointsErrorBody](amazon_license_manager/errors/list_license_server_endpoints_error.py)&#93;</code>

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
<summary><code>def check_in_license(x_amz_target: XAmzTargetAwsLicenseManagerOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.check_in_license(XAmzTargetAwsLicenseManagerOperationsApi.AWS_LICENSE_MANAGER_CHECK_IN_LICENSE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckInLicenseErrorBody
```

**Async**

```python
try:
    await async_client.operations.check_in_license(
        XAmzTargetAwsLicenseManagerOperationsApi.AWS_LICENSE_MANAGER_CHECK_IN_LICENSE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckInLicenseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CheckInLicenseErrorBody](amazon_license_manager/errors/check_in_license_error.py)&#93;</code>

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
<summary><code>def checkout_borrow_license(x_amz_target: XAmzTargetCheckoutBorrowLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.checkout_borrow_license(
        XAmzTargetCheckoutBorrowLicense.AWS_LICENSE_MANAGER_CHECKOUT_BORROW_LICENSE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckoutBorrowLicenseErrorBody
```

**Async**

```python
try:
    await async_client.operations.checkout_borrow_license(
        XAmzTargetCheckoutBorrowLicense.AWS_LICENSE_MANAGER_CHECKOUT_BORROW_LICENSE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckoutBorrowLicenseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CheckoutBorrowLicenseErrorBody](amazon_license_manager/errors/checkout_borrow_license_error.py)&#93;</code>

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
<summary><code>def checkout_license(x_amz_target: XAmzTargetCheckoutLicenseOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.checkout_license(XAmzTargetCheckoutLicense.AWS_LICENSE_MANAGER_CHECKOUT_LICENSE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckoutLicenseErrorBody
```

**Async**

```python
try:
    await async_client.operations.checkout_license(XAmzTargetCheckoutLicense.AWS_LICENSE_MANAGER_CHECKOUT_LICENSE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CheckoutLicenseErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CheckoutLicenseErrorBody](amazon_license_manager/errors/checkout_license_error.py)&#93;</code>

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
<summary><code>def create_grant_version(x_amz_target: XAmzTargetCreateGrantVersionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.create_grant_version(XAmzTargetCreateGrantVersion.AWS_LICENSE_MANAGER_CREATE_GRANT_VERSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGrantVersionErrorBody
```

**Async**

```python
try:
    await async_client.operations.create_grant_version(
        XAmzTargetCreateGrantVersion.AWS_LICENSE_MANAGER_CREATE_GRANT_VERSION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGrantVersionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CreateGrantVersionErrorBody](amazon_license_manager/errors/create_grant_version_error.py)&#93;</code>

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
<summary><code>def create_license_version(x_amz_target: XAmzTargetCreateLicenseVersionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.create_license_version(XAmzTargetCreateLicenseVersion.AWS_LICENSE_MANAGER_CREATE_LICENSE_VERSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseVersionErrorBody
```

**Async**

```python
try:
    await async_client.operations.create_license_version(
        XAmzTargetCreateLicenseVersion.AWS_LICENSE_MANAGER_CREATE_LICENSE_VERSION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLicenseVersionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CreateLicenseVersionErrorBody](amazon_license_manager/errors/create_license_version_error.py)&#93;</code>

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
<summary><code>def extend_license_consumption(x_amz_target: XAmzTargetExtendLicenseConsumptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.extend_license_consumption(
        XAmzTargetExtendLicenseConsumption.AWS_LICENSE_MANAGER_EXTEND_LICENSE_CONSUMPTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ExtendLicenseConsumptionErrorBody
```

**Async**

```python
try:
    await async_client.operations.extend_license_consumption(
        XAmzTargetExtendLicenseConsumption.AWS_LICENSE_MANAGER_EXTEND_LICENSE_CONSUMPTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ExtendLicenseConsumptionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ExtendLicenseConsumptionErrorBody](amazon_license_manager/errors/extend_license_consumption_error.py)&#93;</code>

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
<summary><code>def get_access_token(x_amz_target: XAmzTargetGetAccessTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_access_token(XAmzTargetGetAccessToken.AWS_LICENSE_MANAGER_GET_ACCESS_TOKEN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessTokenErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_access_token(XAmzTargetGetAccessToken.AWS_LICENSE_MANAGER_GET_ACCESS_TOKEN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessTokenErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[GetAccessTokenErrorBody](amazon_license_manager/errors/get_access_token_error.py)&#93;</code>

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
<summary><code>def get_license_usage(x_amz_target: XAmzTargetGetLicenseUsageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_license_usage(XAmzTargetGetLicenseUsage.AWS_LICENSE_MANAGER_GET_LICENSE_USAGE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseUsageErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_license_usage(XAmzTargetGetLicenseUsage.AWS_LICENSE_MANAGER_GET_LICENSE_USAGE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLicenseUsageErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[GetLicenseUsageErrorBody](amazon_license_manager/errors/get_license_usage_error.py)&#93;</code>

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
<summary><code>def get_service_settings(x_amz_target: XAmzTargetGetServiceSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_service_settings(XAmzTargetGetServiceSettings.AWS_LICENSE_MANAGER_GET_SERVICE_SETTINGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetServiceSettingsErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_service_settings(
        XAmzTargetGetServiceSettings.AWS_LICENSE_MANAGER_GET_SERVICE_SETTINGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetServiceSettingsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[GetServiceSettingsErrorBody](amazon_license_manager/errors/get_service_settings_error.py)&#93;</code>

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
<summary><code>def get_service_settings_aws_license_manager_operations_api(*, request_options: RequestOptionsOrDict | None = None) -> LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse</code></summary>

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
try:
    response = client.operations.get_service_settings_aws_license_manager_operations_api()
    # TODO: Handle 'response' of type LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_service_settings_aws_license_manager_operations_api()
    # TODO: Handle 'response' of type LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody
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

**OnSuccess**: <code>[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse](amazon_license_manager/models/license_manager_linux_subscriptions_get_service_settings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[GetServiceSettingsAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/get_service_settings_aws_license_manager_operations_api_error.py)&#93;</code>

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
<summary><code>def list_assets_for_license_asset_group(x_amz_target: XAmzTargetListAssetsForLicenseAssetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_assets_for_license_asset_group(
        XAmzTargetListAssetsForLicenseAssetGroup.AWS_LICENSE_MANAGER_LIST_ASSETS_FOR_LICENSE_ASSET_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssetsForLicenseAssetGroupErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_assets_for_license_asset_group(
        XAmzTargetListAssetsForLicenseAssetGroup.AWS_LICENSE_MANAGER_LIST_ASSETS_FOR_LICENSE_ASSET_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssetsForLicenseAssetGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListAssetsForLicenseAssetGroupErrorBody](amazon_license_manager/errors/list_assets_for_license_asset_group_error.py)&#93;</code>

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
<summary><code>def list_associations_for_license_configuration(x_amz_target: XAmzTargetListAssociationsForLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_associations_for_license_configuration(
        XAmzTargetListAssociationsForLicenseConfiguration.AWS_LICENSE_MANAGER_LIST_ASSOCIATIONS_FOR_LICENSE_CONFIGURATION,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssociationsForLicenseConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_associations_for_license_configuration(
        XAmzTargetListAssociationsForLicenseConfiguration.AWS_LICENSE_MANAGER_LIST_ASSOCIATIONS_FOR_LICENSE_CONFIGURATION,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssociationsForLicenseConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListAssociationsForLicenseConfigurationErrorBody](amazon_license_manager/errors/list_associations_for_license_configuration_error.py)&#93;</code>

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
<summary><code>def list_distributed_grants(x_amz_target: XAmzTargetListDistributedGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_distributed_grants(
        XAmzTargetListDistributedGrants.AWS_LICENSE_MANAGER_LIST_DISTRIBUTED_GRANTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDistributedGrantsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_distributed_grants(
        XAmzTargetListDistributedGrants.AWS_LICENSE_MANAGER_LIST_DISTRIBUTED_GRANTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDistributedGrantsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListDistributedGrantsErrorBody](amazon_license_manager/errors/list_distributed_grants_error.py)&#93;</code>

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
<summary><code>def list_failures_for_license_configuration_operations(x_amz_target: XAmzTargetListFailuresForLicenseConfigurationOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_failures_for_license_configuration_operations(
        XAmzTargetListFailuresForLicenseConfigurationOperations.AWS_LICENSE_MANAGER_LIST_FAILURES_FOR_LICENSE_CONFIGURATION_OPERATIONS,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFailuresForLicenseConfigurationOperationsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_failures_for_license_configuration_operations(
        XAmzTargetListFailuresForLicenseConfigurationOperations.AWS_LICENSE_MANAGER_LIST_FAILURES_FOR_LICENSE_CONFIGURATION_OPERATIONS,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFailuresForLicenseConfigurationOperationsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListFailuresForLicenseConfigurationOperationsErrorBody](amazon_license_manager/errors/list_failures_for_license_configuration_operations_error.py)&#93;</code>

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
<summary><code>def list_instances(*, body: InstanceListInstancesRequest | InstanceListInstancesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListInstancesResponse</code></summary>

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
try:
    response = client.operations.list_instances()
    # TODO: Handle 'response' of type ListInstancesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstancesErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_instances()
    # TODO: Handle 'response' of type ListInstancesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstancesErrorBody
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

**OnSuccess**: <code>[ListInstancesResponse](amazon_license_manager/models/list_instances_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListInstancesErrorBody](amazon_license_manager/errors/list_instances_error.py)&#93;</code>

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
<summary><code>def list_license_specifications_for_resource(x_amz_target: XAmzTargetListLicenseSpecificationsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_license_specifications_for_resource(
        XAmzTargetListLicenseSpecificationsForResource.AWS_LICENSE_MANAGER_LIST_LICENSE_SPECIFICATIONS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseSpecificationsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_license_specifications_for_resource(
        XAmzTargetListLicenseSpecificationsForResource.AWS_LICENSE_MANAGER_LIST_LICENSE_SPECIFICATIONS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseSpecificationsForResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListLicenseSpecificationsForResourceErrorBody](amazon_license_manager/errors/list_license_specifications_for_resource_error.py)&#93;</code>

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
<summary><code>def list_license_versions(x_amz_target: XAmzTargetListLicenseVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_license_versions(XAmzTargetListLicenseVersions.AWS_LICENSE_MANAGER_LIST_LICENSE_VERSIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseVersionsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_license_versions(
        XAmzTargetListLicenseVersions.AWS_LICENSE_MANAGER_LIST_LICENSE_VERSIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLicenseVersionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListLicenseVersionsErrorBody](amazon_license_manager/errors/list_license_versions_error.py)&#93;</code>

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
<summary><code>def list_received_grants(x_amz_target: XAmzTargetListReceivedGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_received_grants(XAmzTargetListReceivedGrants.AWS_LICENSE_MANAGER_LIST_RECEIVED_GRANTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReceivedGrantsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_received_grants(
        XAmzTargetListReceivedGrants.AWS_LICENSE_MANAGER_LIST_RECEIVED_GRANTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReceivedGrantsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListReceivedGrantsErrorBody](amazon_license_manager/errors/list_received_grants_error.py)&#93;</code>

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
<summary><code>def list_received_grants_for_organization(x_amz_target: XAmzTargetListReceivedGrantsForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_received_grants_for_organization(
        XAmzTargetListReceivedGrantsForOrganization.AWS_LICENSE_MANAGER_LIST_RECEIVED_GRANTS_FOR_ORGANIZATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReceivedGrantsForOrganizationErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_received_grants_for_organization(
        XAmzTargetListReceivedGrantsForOrganization.AWS_LICENSE_MANAGER_LIST_RECEIVED_GRANTS_FOR_ORGANIZATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReceivedGrantsForOrganizationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListReceivedGrantsForOrganizationErrorBody](amazon_license_manager/errors/list_received_grants_for_organization_error.py)&#93;</code>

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
<summary><code>def list_received_licenses(x_amz_target: XAmzTargetListReceivedLicensesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_received_licenses(XAmzTargetListReceivedLicenses.AWS_LICENSE_MANAGER_LIST_RECEIVED_LICENSES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReceivedLicensesErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_received_licenses(
        XAmzTargetListReceivedLicenses.AWS_LICENSE_MANAGER_LIST_RECEIVED_LICENSES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReceivedLicensesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListReceivedLicensesErrorBody](amazon_license_manager/errors/list_received_licenses_error.py)&#93;</code>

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
<summary><code>def list_received_licenses_for_organization(x_amz_target: XAmzTargetListReceivedLicensesForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_received_licenses_for_organization(
        XAmzTargetListReceivedLicensesForOrganization.AWS_LICENSE_MANAGER_LIST_RECEIVED_LICENSES_FOR_ORGANIZATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReceivedLicensesForOrganizationErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_received_licenses_for_organization(
        XAmzTargetListReceivedLicensesForOrganization.AWS_LICENSE_MANAGER_LIST_RECEIVED_LICENSES_FOR_ORGANIZATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReceivedLicensesForOrganizationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListReceivedLicensesForOrganizationErrorBody](amazon_license_manager/errors/list_received_licenses_for_organization_error.py)&#93;</code>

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
<summary><code>def list_resource_inventory(x_amz_target: XAmzTargetListResourceInventoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_resource_inventory(
        XAmzTargetListResourceInventory.AWS_LICENSE_MANAGER_LIST_RESOURCE_INVENTORY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListResourceInventoryErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_resource_inventory(
        XAmzTargetListResourceInventory.AWS_LICENSE_MANAGER_LIST_RESOURCE_INVENTORY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListResourceInventoryErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListResourceInventoryErrorBody](amazon_license_manager/errors/list_resource_inventory_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_tags_for_resource(XAmzTargetListTagsForResource.AWS_LICENSE_MANAGER_LIST_TAGS_FOR_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_tags_for_resource(
        XAmzTargetListTagsForResource.AWS_LICENSE_MANAGER_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_license_manager/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource1(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> LicenseManagerUserSubscriptionsListTagsForResourceResponse</code></summary>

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
try:
    response = client.operations.list_tags_for_resource1("some example string")
    # TODO: Handle 'response' of type LicenseManagerUserSubscriptionsListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResource1ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_tags_for_resource1("some example string")
    # TODO: Handle 'response' of type LicenseManagerUserSubscriptionsListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResource1ErrorBody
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

**OnSuccess**: <code>[LicenseManagerUserSubscriptionsListTagsForResourceResponse](amazon_license_manager/models/license_manager_user_subscriptions_list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListTagsForResource1ErrorBody](amazon_license_manager/errors/list_tags_for_resource1_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource_aws_license_manager_operations_api(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> LicenseManagerLinuxSubscriptionsListTagsForResourceResponse</code></summary>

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
try:
    response = client.operations.list_tags_for_resource_aws_license_manager_operations_api("some example string")
    # TODO: Handle 'response' of type LicenseManagerLinuxSubscriptionsListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_tags_for_resource_aws_license_manager_operations_api(
        "some example string"
    )
    # TODO: Handle 'response' of type LicenseManagerLinuxSubscriptionsListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody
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

**OnSuccess**: <code>[LicenseManagerLinuxSubscriptionsListTagsForResourceResponse](amazon_license_manager/models/license_manager_linux_subscriptions_list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListTagsForResourceAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/list_tags_for_resource_aws_license_manager_operations_api_error.py)&#93;</code>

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
<summary><code>def list_usage_for_license_configuration(x_amz_target: XAmzTargetListUsageForLicenseConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_usage_for_license_configuration(
        XAmzTargetListUsageForLicenseConfiguration.AWS_LICENSE_MANAGER_LIST_USAGE_FOR_LICENSE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListUsageForLicenseConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_usage_for_license_configuration(
        XAmzTargetListUsageForLicenseConfiguration.AWS_LICENSE_MANAGER_LIST_USAGE_FOR_LICENSE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListUsageForLicenseConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListUsageForLicenseConfigurationErrorBody](amazon_license_manager/errors/list_usage_for_license_configuration_error.py)&#93;</code>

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
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.tag_resource(XAmzTargetTagResource.AWS_LICENSE_MANAGER_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.tag_resource(XAmzTargetTagResource.AWS_LICENSE_MANAGER_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_license_manager/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def tag_resource1(resource_arn: str, *, body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.tag_resource1("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResource1ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.tag_resource1("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResource1ErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[TagResource1ErrorBody](amazon_license_manager/errors/tag_resource1_error.py)&#93;</code>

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
<summary><code>def tag_resource_aws_license_manager_operations_api(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.tag_resource_aws_license_manager_operations_api("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceAwsLicenseManagerOperationsApiErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.tag_resource_aws_license_manager_operations_api("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceAwsLicenseManagerOperationsApiErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[TagResourceAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/tag_resource_aws_license_manager_operations_api_error.py)&#93;</code>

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
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.untag_resource(XAmzTargetUntagResource.AWS_LICENSE_MANAGER_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.untag_resource(XAmzTargetUntagResource.AWS_LICENSE_MANAGER_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_license_manager/errors/untag_resource_error.py)&#93;</code>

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
<summary><code>def untag_resource1(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.untag_resource1("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResource1ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.untag_resource1("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResource1ErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[UntagResource1ErrorBody](amazon_license_manager/errors/untag_resource1_error.py)&#93;</code>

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
<summary><code>def untag_resource_aws_license_manager_operations_api(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.untag_resource_aws_license_manager_operations_api(
        "some example string", ["some example string"]
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceAwsLicenseManagerOperationsApiErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.untag_resource_aws_license_manager_operations_api(
        "some example string", ["some example string"]
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceAwsLicenseManagerOperationsApiErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[UntagResourceAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/untag_resource_aws_license_manager_operations_api_error.py)&#93;</code>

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
<summary><code>def update_license_specifications_for_resource(x_amz_target: XAmzTargetUpdateLicenseSpecificationsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.update_license_specifications_for_resource(
        XAmzTargetUpdateLicenseSpecificationsForResource.AWS_LICENSE_MANAGER_UPDATE_LICENSE_SPECIFICATIONS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLicenseSpecificationsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_license_specifications_for_resource(
        XAmzTargetUpdateLicenseSpecificationsForResource.AWS_LICENSE_MANAGER_UPDATE_LICENSE_SPECIFICATIONS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLicenseSpecificationsForResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[UpdateLicenseSpecificationsForResourceErrorBody](amazon_license_manager/errors/update_license_specifications_for_resource_error.py)&#93;</code>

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
<summary><code>def update_service_settings(x_amz_target: XAmzTargetUpdateServiceSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.update_service_settings(
        XAmzTargetUpdateServiceSettings.AWS_LICENSE_MANAGER_UPDATE_SERVICE_SETTINGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateServiceSettingsErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_service_settings(
        XAmzTargetUpdateServiceSettings.AWS_LICENSE_MANAGER_UPDATE_SERVICE_SETTINGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateServiceSettingsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[UpdateServiceSettingsErrorBody](amazon_license_manager/errors/update_service_settings_error.py)&#93;</code>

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
<summary><code>def update_service_settings_aws_license_manager_operations_api(*, body: SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse</code></summary>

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
try:
    response = client.operations.update_service_settings_aws_license_manager_operations_api()
    # TODO: Handle 'response' of type LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_service_settings_aws_license_manager_operations_api()
    # TODO: Handle 'response' of type LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody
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

**OnSuccess**: <code>[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse](amazon_license_manager/models/license_manager_linux_subscriptions_update_service_settings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[UpdateServiceSettingsAwsLicenseManagerOperationsApiErrorBody](amazon_license_manager/errors/update_service_settings_aws_license_manager_operations_api_error.py)&#93;</code>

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
<summary><code>def deregister_subscription_provider(*, body: SubscriptionDeregisterSubscriptionProviderRequest | SubscriptionDeregisterSubscriptionProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.subscription_api.deregister_subscription_provider()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterSubscriptionProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.subscription_api.deregister_subscription_provider()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterSubscriptionProviderErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[DeregisterSubscriptionProviderErrorBody](amazon_license_manager/errors/deregister_subscription_provider_error.py)&#93;</code>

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
<summary><code>def get_registered_subscription_provider(*, body: SubscriptionGetRegisteredSubscriptionProviderRequest | SubscriptionGetRegisteredSubscriptionProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetRegisteredSubscriptionProviderResponse</code></summary>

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
try:
    response = client.subscription_api.get_registered_subscription_provider()
    # TODO: Handle 'response' of type GetRegisteredSubscriptionProviderResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRegisteredSubscriptionProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.subscription_api.get_registered_subscription_provider()
    # TODO: Handle 'response' of type GetRegisteredSubscriptionProviderResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRegisteredSubscriptionProviderErrorBody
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

**OnSuccess**: <code>[GetRegisteredSubscriptionProviderResponse](amazon_license_manager/models/get_registered_subscription_provider_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[GetRegisteredSubscriptionProviderErrorBody](amazon_license_manager/errors/get_registered_subscription_provider_error.py)&#93;</code>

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
<summary><code>def get_service_settings2(*, request_options: RequestOptionsOrDict | None = None) -> LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse</code></summary>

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
try:
    response = client.subscription_api.get_service_settings2()
    # TODO: Handle 'response' of type LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetServiceSettings2ErrorBody
```

**Async**

```python
try:
    response = await async_client.subscription_api.get_service_settings2()
    # TODO: Handle 'response' of type LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetServiceSettings2ErrorBody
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

**OnSuccess**: <code>[LicenseManagerLinuxSubscriptionsGetServiceSettingsResponse](amazon_license_manager/models/license_manager_linux_subscriptions_get_service_settings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[GetServiceSettings2ErrorBody](amazon_license_manager/errors/get_service_settings2_error.py)&#93;</code>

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
<summary><code>def list_linux_subscription_instances(*, body: SubscriptionListLinuxSubscriptionInstancesRequest | SubscriptionListLinuxSubscriptionInstancesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListLinuxSubscriptionInstancesResponse</code></summary>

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
try:
    response = client.subscription_api.list_linux_subscription_instances()
    # TODO: Handle 'response' of type ListLinuxSubscriptionInstancesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLinuxSubscriptionInstancesErrorBody
```

**Async**

```python
try:
    response = await async_client.subscription_api.list_linux_subscription_instances()
    # TODO: Handle 'response' of type ListLinuxSubscriptionInstancesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLinuxSubscriptionInstancesErrorBody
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

**OnSuccess**: <code>[ListLinuxSubscriptionInstancesResponse](amazon_license_manager/models/list_linux_subscription_instances_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListLinuxSubscriptionInstancesErrorBody](amazon_license_manager/errors/list_linux_subscription_instances_error.py)&#93;</code>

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
<summary><code>def list_linux_subscriptions(*, body: SubscriptionListLinuxSubscriptionsRequest | SubscriptionListLinuxSubscriptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListLinuxSubscriptionsResponse</code></summary>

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
try:
    response = client.subscription_api.list_linux_subscriptions()
    # TODO: Handle 'response' of type ListLinuxSubscriptionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLinuxSubscriptionsErrorBody
```

**Async**

```python
try:
    response = await async_client.subscription_api.list_linux_subscriptions()
    # TODO: Handle 'response' of type ListLinuxSubscriptionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLinuxSubscriptionsErrorBody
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

**OnSuccess**: <code>[ListLinuxSubscriptionsResponse](amazon_license_manager/models/list_linux_subscriptions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListLinuxSubscriptionsErrorBody](amazon_license_manager/errors/list_linux_subscriptions_error.py)&#93;</code>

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
<summary><code>def list_registered_subscription_providers(*, body: SubscriptionListRegisteredSubscriptionProvidersRequest | SubscriptionListRegisteredSubscriptionProvidersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListRegisteredSubscriptionProvidersResponse</code></summary>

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
try:
    response = client.subscription_api.list_registered_subscription_providers()
    # TODO: Handle 'response' of type ListRegisteredSubscriptionProvidersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRegisteredSubscriptionProvidersErrorBody
```

**Async**

```python
try:
    response = await async_client.subscription_api.list_registered_subscription_providers()
    # TODO: Handle 'response' of type ListRegisteredSubscriptionProvidersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRegisteredSubscriptionProvidersErrorBody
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

**OnSuccess**: <code>[ListRegisteredSubscriptionProvidersResponse](amazon_license_manager/models/list_registered_subscription_providers_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListRegisteredSubscriptionProvidersErrorBody](amazon_license_manager/errors/list_registered_subscription_providers_error.py)&#93;</code>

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
<summary><code>def register_subscription_provider(*, body: SubscriptionRegisterSubscriptionProviderRequest | SubscriptionRegisterSubscriptionProviderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RegisterSubscriptionProviderResponse</code></summary>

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
try:
    response = client.subscription_api.register_subscription_provider()
    # TODO: Handle 'response' of type RegisterSubscriptionProviderResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterSubscriptionProviderErrorBody
```

**Async**

```python
try:
    response = await async_client.subscription_api.register_subscription_provider()
    # TODO: Handle 'response' of type RegisterSubscriptionProviderResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterSubscriptionProviderErrorBody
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

**OnSuccess**: <code>[RegisterSubscriptionProviderResponse](amazon_license_manager/models/register_subscription_provider_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[RegisterSubscriptionProviderErrorBody](amazon_license_manager/errors/register_subscription_provider_error.py)&#93;</code>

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
<summary><code>def update_service_settings2(*, body: SubscriptionUpdateServiceSettingsRequest | SubscriptionUpdateServiceSettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse</code></summary>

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
try:
    response = client.subscription_api.update_service_settings2()
    # TODO: Handle 'response' of type LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateServiceSettings2ErrorBody
```

**Async**

```python
try:
    response = await async_client.subscription_api.update_service_settings2()
    # TODO: Handle 'response' of type LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateServiceSettings2ErrorBody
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

**OnSuccess**: <code>[LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse](amazon_license_manager/models/license_manager_linux_subscriptions_update_service_settings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[UpdateServiceSettings2ErrorBody](amazon_license_manager/errors/update_service_settings2_error.py)&#93;</code>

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
<summary><code>def create_token(x_amz_target: XAmzTargetAwsLicenseManagerTokenApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.token.create_token(XAmzTargetAwsLicenseManagerTokenApi.AWS_LICENSE_MANAGER_CREATE_TOKEN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTokenErrorBody
```

**Async**

```python
try:
    await async_client.token.create_token(XAmzTargetAwsLicenseManagerTokenApi.AWS_LICENSE_MANAGER_CREATE_TOKEN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTokenErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[CreateTokenErrorBody](amazon_license_manager/errors/create_token_error.py)&#93;</code>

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
<summary><code>def delete_token(x_amz_target: XAmzTargetDeleteTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.token.delete_token(XAmzTargetDeleteToken.AWS_LICENSE_MANAGER_DELETE_TOKEN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTokenErrorBody
```

**Async**

```python
try:
    await async_client.token.delete_token(XAmzTargetDeleteToken.AWS_LICENSE_MANAGER_DELETE_TOKEN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTokenErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[DeleteTokenErrorBody](amazon_license_manager/errors/delete_token_error.py)&#93;</code>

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
<summary><code>def list_tokens(x_amz_target: XAmzTargetListTokensOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.token.list_tokens(XAmzTargetListTokens.AWS_LICENSE_MANAGER_LIST_TOKENS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTokensErrorBody
```

**Async**

```python
try:
    await async_client.token.list_tokens(XAmzTargetListTokens.AWS_LICENSE_MANAGER_LIST_TOKENS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTokensErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListTokensErrorBody](amazon_license_manager/errors/list_tokens_error.py)&#93;</code>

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
<summary><code>def associate_user(*, body: UserAssociateUserRequest | UserAssociateUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AssociateUserResponse</code></summary>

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
try:
    response = client.user.associate_user()
    # TODO: Handle 'response' of type AssociateUserResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateUserErrorBody
```

**Async**

```python
try:
    response = await async_client.user.associate_user()
    # TODO: Handle 'response' of type AssociateUserResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateUserErrorBody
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

**OnSuccess**: <code>[AssociateUserResponse](amazon_license_manager/models/associate_user_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[AssociateUserErrorBody](amazon_license_manager/errors/associate_user_error.py)&#93;</code>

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
<summary><code>def disassociate_user(*, body: UserDisassociateUserRequest | UserDisassociateUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DisassociateUserResponse</code></summary>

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
try:
    response = client.user.disassociate_user()
    # TODO: Handle 'response' of type DisassociateUserResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateUserErrorBody
```

**Async**

```python
try:
    response = await async_client.user.disassociate_user()
    # TODO: Handle 'response' of type DisassociateUserResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateUserErrorBody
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

**OnSuccess**: <code>[DisassociateUserResponse](amazon_license_manager/models/disassociate_user_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[DisassociateUserErrorBody](amazon_license_manager/errors/disassociate_user_error.py)&#93;</code>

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
<summary><code>def list_product_subscriptions(*, body: UserListProductSubscriptionsRequest | UserListProductSubscriptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListProductSubscriptionsResponse</code></summary>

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
try:
    response = client.user.list_product_subscriptions()
    # TODO: Handle 'response' of type ListProductSubscriptionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProductSubscriptionsErrorBody
```

**Async**

```python
try:
    response = await async_client.user.list_product_subscriptions()
    # TODO: Handle 'response' of type ListProductSubscriptionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProductSubscriptionsErrorBody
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

**OnSuccess**: <code>[ListProductSubscriptionsResponse](amazon_license_manager/models/list_product_subscriptions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListProductSubscriptionsErrorBody](amazon_license_manager/errors/list_product_subscriptions_error.py)&#93;</code>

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
<summary><code>def list_user_associations(*, body: UserListUserAssociationsRequest | UserListUserAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListUserAssociationsResponse</code></summary>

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
try:
    response = client.user.list_user_associations()
    # TODO: Handle 'response' of type ListUserAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListUserAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.user.list_user_associations()
    # TODO: Handle 'response' of type ListUserAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListUserAssociationsErrorBody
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

**OnSuccess**: <code>[ListUserAssociationsResponse](amazon_license_manager/models/list_user_associations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[ListUserAssociationsErrorBody](amazon_license_manager/errors/list_user_associations_error.py)&#93;</code>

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
<summary><code>def start_product_subscription(*, body: UserStartProductSubscriptionRequest | UserStartProductSubscriptionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartProductSubscriptionResponse</code></summary>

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
try:
    response = client.user.start_product_subscription()
    # TODO: Handle 'response' of type StartProductSubscriptionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartProductSubscriptionErrorBody
```

**Async**

```python
try:
    response = await async_client.user.start_product_subscription()
    # TODO: Handle 'response' of type StartProductSubscriptionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartProductSubscriptionErrorBody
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

**OnSuccess**: <code>[StartProductSubscriptionResponse](amazon_license_manager/models/start_product_subscription_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[StartProductSubscriptionErrorBody](amazon_license_manager/errors/start_product_subscription_error.py)&#93;</code>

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
<summary><code>def stop_product_subscription(*, body: UserStopProductSubscriptionRequest | UserStopProductSubscriptionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StopProductSubscriptionResponse</code></summary>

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
try:
    response = client.user.stop_product_subscription()
    # TODO: Handle 'response' of type StopProductSubscriptionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopProductSubscriptionErrorBody
```

**Async**

```python
try:
    response = await async_client.user.stop_product_subscription()
    # TODO: Handle 'response' of type StopProductSubscriptionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopProductSubscriptionErrorBody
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

**OnSuccess**: <code>[StopProductSubscriptionResponse](amazon_license_manager/models/stop_product_subscription_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_license_manager/core/exceptions.py)&#91;[StopProductSubscriptionErrorBody](amazon_license_manager/errors/stop_product_subscription_error.py)&#93;</code>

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

