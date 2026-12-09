<!-- Generated file — do not edit; regenerated with the SDK. -->

# Token — operations

Accessor: `client.token` · Source: `amazon_license_manager/apis/token.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.token.create_token

- **Route**: `POST /#CreateToken`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_token(x_amz_target: XAmzTargetAwsLicenseManagerTokenApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTokenErrorBody]`
- **Error**: `CreateTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsLicenseManagerTokenApiOrStr` | `amazon_license_manager/models/enums/x_amz_target_aws_license_manager_token_api.py` |
| `CreateTokenErrorBody` | `amazon_license_manager/errors/create_token_error.py` |

### client.token.delete_token

- **Route**: `POST /#DeleteToken`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_token(x_amz_target: XAmzTargetDeleteTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTokenErrorBody]`
- **Error**: `DeleteTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTokenOrStr` | `amazon_license_manager/models/enums/x_amz_target_delete_token.py` |
| `DeleteTokenErrorBody` | `amazon_license_manager/errors/delete_token_error.py` |

### client.token.list_tokens

- **Route**: `POST /#ListTokens`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tokens(x_amz_target: XAmzTargetListTokensOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTokensErrorBody]`
- **Error**: `ListTokensErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTokensOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_tokens.py` |
| `ListTokensErrorBody` | `amazon_license_manager/errors/list_tokens_error.py` |

