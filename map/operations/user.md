<!-- Generated file — do not edit; regenerated with the SDK. -->

# User — operations

Accessor: `client.user` · Source: `amazon_license_manager/apis/user.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.user.associate_user

- **Route**: `POST /user/AssociateUser`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def associate_user(*, body: UserAssociateUserRequest | UserAssociateUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AssociateUserResponse`
- **Returns (raw)**: `ApiResult[AssociateUserResponse, AssociateUserErrorBody]`
- **Error**: `AssociateUserErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `LicenseManagerUserSubscriptionsConflictException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UserAssociateUserRequest` | `amazon_license_manager/models/user_associate_user_request.py` |
| `UserAssociateUserRequestDict` | `amazon_license_manager/models/user_associate_user_request.py` |
| `AssociateUserResponse` | `amazon_license_manager/models/associate_user_response.py` |
| `AssociateUserErrorBody` | `amazon_license_manager/errors/associate_user_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `LicenseManagerUserSubscriptionsConflictException` | `amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py` |

### client.user.disassociate_user

- **Route**: `POST /user/DisassociateUser`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def disassociate_user(*, body: UserDisassociateUserRequest | UserDisassociateUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DisassociateUserResponse`
- **Returns (raw)**: `ApiResult[DisassociateUserResponse, DisassociateUserErrorBody]`
- **Error**: `DisassociateUserErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `LicenseManagerUserSubscriptionsConflictException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UserDisassociateUserRequest` | `amazon_license_manager/models/user_disassociate_user_request.py` |
| `UserDisassociateUserRequestDict` | `amazon_license_manager/models/user_disassociate_user_request.py` |
| `DisassociateUserResponse` | `amazon_license_manager/models/disassociate_user_response.py` |
| `DisassociateUserErrorBody` | `amazon_license_manager/errors/disassociate_user_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `LicenseManagerUserSubscriptionsConflictException` | `amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py` |

### client.user.list_product_subscriptions

- **Route**: `POST /user/ListProductSubscriptions`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def list_product_subscriptions(*, body: UserListProductSubscriptionsRequest | UserListProductSubscriptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListProductSubscriptionsResponse`
- **Returns (raw)**: `ApiResult[ListProductSubscriptionsResponse, ListProductSubscriptionsErrorBody]`
- **Error**: `ListProductSubscriptionsErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `LicenseManagerUserSubscriptionsConflictException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UserListProductSubscriptionsRequest` | `amazon_license_manager/models/user_list_product_subscriptions_request.py` |
| `UserListProductSubscriptionsRequestDict` | `amazon_license_manager/models/user_list_product_subscriptions_request.py` |
| `ListProductSubscriptionsResponse` | `amazon_license_manager/models/list_product_subscriptions_response.py` |
| `ListProductSubscriptionsErrorBody` | `amazon_license_manager/errors/list_product_subscriptions_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `LicenseManagerUserSubscriptionsConflictException` | `amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py` |

### client.user.list_user_associations

- **Route**: `POST /user/ListUserAssociations`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def list_user_associations(*, body: UserListUserAssociationsRequest | UserListUserAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListUserAssociationsResponse`
- **Returns (raw)**: `ApiResult[ListUserAssociationsResponse, ListUserAssociationsErrorBody]`
- **Error**: `ListUserAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `LicenseManagerUserSubscriptionsConflictException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UserListUserAssociationsRequest` | `amazon_license_manager/models/user_list_user_associations_request.py` |
| `UserListUserAssociationsRequestDict` | `amazon_license_manager/models/user_list_user_associations_request.py` |
| `ListUserAssociationsResponse` | `amazon_license_manager/models/list_user_associations_response.py` |
| `ListUserAssociationsErrorBody` | `amazon_license_manager/errors/list_user_associations_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `LicenseManagerUserSubscriptionsConflictException` | `amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py` |

### client.user.start_product_subscription

- **Route**: `POST /user/StartProductSubscription`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def start_product_subscription(*, body: UserStartProductSubscriptionRequest | UserStartProductSubscriptionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartProductSubscriptionResponse`
- **Returns (raw)**: `ApiResult[StartProductSubscriptionResponse, StartProductSubscriptionErrorBody]`
- **Error**: `StartProductSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `LicenseManagerUserSubscriptionsConflictException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UserStartProductSubscriptionRequest` | `amazon_license_manager/models/user_start_product_subscription_request.py` |
| `UserStartProductSubscriptionRequestDict` | `amazon_license_manager/models/user_start_product_subscription_request.py` |
| `StartProductSubscriptionResponse` | `amazon_license_manager/models/start_product_subscription_response.py` |
| `StartProductSubscriptionErrorBody` | `amazon_license_manager/errors/start_product_subscription_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `LicenseManagerUserSubscriptionsConflictException` | `amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py` |

### client.user.stop_product_subscription

- **Route**: `POST /user/StopProductSubscription`
- **Auth**: `sigv4`
- **Server**: `default_aws_license_manager_identity_provider_api`
- **Signature**: `def stop_product_subscription(*, body: UserStopProductSubscriptionRequest | UserStopProductSubscriptionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StopProductSubscriptionResponse`
- **Returns (raw)**: `ApiResult[StopProductSubscriptionResponse, StopProductSubscriptionErrorBody]`
- **Error**: `StopProductSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `LicenseManagerUserSubscriptionsAccessDeniedException` [400] · `LicenseManagerUserSubscriptionsResourceNotFoundException` [404] · `LicenseManagerUserSubscriptionsConflictException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UserStopProductSubscriptionRequest` | `amazon_license_manager/models/user_stop_product_subscription_request.py` |
| `UserStopProductSubscriptionRequestDict` | `amazon_license_manager/models/user_stop_product_subscription_request.py` |
| `StopProductSubscriptionResponse` | `amazon_license_manager/models/stop_product_subscription_response.py` |
| `StopProductSubscriptionErrorBody` | `amazon_license_manager/errors/stop_product_subscription_error.py` |
| `LicenseManagerUserSubscriptionsAccessDeniedException` | `amazon_license_manager/models/license_manager_user_subscriptions_access_denied_exception.py` |
| `LicenseManagerUserSubscriptionsResourceNotFoundException` | `amazon_license_manager/models/license_manager_user_subscriptions_resource_not_found_exception.py` |
| `LicenseManagerUserSubscriptionsConflictException` | `amazon_license_manager/models/license_manager_user_subscriptions_conflict_exception.py` |

