<!-- Generated file — do not edit; regenerated with the SDK. -->

# GrantApi — operations

Accessor: `client.grant_api` · Source: `amazon_license_manager/apis/grant_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.grant_api.accept_grant

- **Route**: `POST /#AcceptGrant`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_grant(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AcceptGrantErrorBody]`
- **Error**: `AcceptGrantErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_license_manager/models/enums/x_amz_target.py` |
| `AcceptGrantErrorBody` | `amazon_license_manager/errors/accept_grant_error.py` |

### client.grant_api.create_grant

- **Route**: `POST /#CreateGrant`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_grant(x_amz_target: XAmzTargetCreateGrantOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGrantErrorBody]`
- **Error**: `CreateGrantErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateGrantOrStr` | `amazon_license_manager/models/enums/x_amz_target_create_grant.py` |
| `CreateGrantErrorBody` | `amazon_license_manager/errors/create_grant_error.py` |

### client.grant_api.delete_grant

- **Route**: `POST /#DeleteGrant`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_grant(x_amz_target: XAmzTargetDeleteGrantOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteGrantErrorBody]`
- **Error**: `DeleteGrantErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteGrantOrStr` | `amazon_license_manager/models/enums/x_amz_target_delete_grant.py` |
| `DeleteGrantErrorBody` | `amazon_license_manager/errors/delete_grant_error.py` |

### client.grant_api.get_grant

- **Route**: `POST /#GetGrant`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_grant(x_amz_target: XAmzTargetGetGrantOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetGrantErrorBody]`
- **Error**: `GetGrantErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetGrantOrStr` | `amazon_license_manager/models/enums/x_amz_target_get_grant.py` |
| `GetGrantErrorBody` | `amazon_license_manager/errors/get_grant_error.py` |

### client.grant_api.reject_grant

- **Route**: `POST /#RejectGrant`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reject_grant(x_amz_target: XAmzTargetRejectGrantOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RejectGrantErrorBody]`
- **Error**: `RejectGrantErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRejectGrantOrStr` | `amazon_license_manager/models/enums/x_amz_target_reject_grant.py` |
| `RejectGrantErrorBody` | `amazon_license_manager/errors/reject_grant_error.py` |

