<!-- Generated file — do not edit; regenerated with the SDK. -->

# LicenseAssetRulesetApi — operations

Accessor: `client.license_asset_ruleset_api` · Source: `amazon_license_manager/apis/license_asset_ruleset_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.license_asset_ruleset_api.create_license_asset_ruleset

- **Route**: `POST /#CreateLicenseAssetRuleset`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_license_asset_ruleset(x_amz_target: XAmzTargetAwsLicenseManagerLicenseAssetRulesetApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLicenseAssetRulesetErrorBody]`
- **Error**: `CreateLicenseAssetRulesetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsLicenseManagerLicenseAssetRulesetApiOrStr` | `amazon_license_manager/models/enums/x_amz_target_aws_license_manager_license_asset_ruleset_api.py` |
| `CreateLicenseAssetRulesetErrorBody` | `amazon_license_manager/errors/create_license_asset_ruleset_error.py` |

### client.license_asset_ruleset_api.delete_license_asset_ruleset

- **Route**: `POST /#DeleteLicenseAssetRuleset`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_license_asset_ruleset(x_amz_target: XAmzTargetDeleteLicenseAssetRulesetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLicenseAssetRulesetErrorBody]`
- **Error**: `DeleteLicenseAssetRulesetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLicenseAssetRulesetOrStr` | `amazon_license_manager/models/enums/x_amz_target_delete_license_asset_ruleset.py` |
| `DeleteLicenseAssetRulesetErrorBody` | `amazon_license_manager/errors/delete_license_asset_ruleset_error.py` |

### client.license_asset_ruleset_api.get_license_asset_ruleset

- **Route**: `POST /#GetLicenseAssetRuleset`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_license_asset_ruleset(x_amz_target: XAmzTargetGetLicenseAssetRulesetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLicenseAssetRulesetErrorBody]`
- **Error**: `GetLicenseAssetRulesetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLicenseAssetRulesetOrStr` | `amazon_license_manager/models/enums/x_amz_target_get_license_asset_ruleset.py` |
| `GetLicenseAssetRulesetErrorBody` | `amazon_license_manager/errors/get_license_asset_ruleset_error.py` |

### client.license_asset_ruleset_api.list_license_asset_rulesets

- **Route**: `POST /#ListLicenseAssetRulesets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_license_asset_rulesets(x_amz_target: XAmzTargetListLicenseAssetRulesetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLicenseAssetRulesetsErrorBody]`
- **Error**: `ListLicenseAssetRulesetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLicenseAssetRulesetsOrStr` | `amazon_license_manager/models/enums/x_amz_target_list_license_asset_rulesets.py` |
| `ListLicenseAssetRulesetsErrorBody` | `amazon_license_manager/errors/list_license_asset_rulesets_error.py` |

### client.license_asset_ruleset_api.update_license_asset_ruleset

- **Route**: `POST /#UpdateLicenseAssetRuleset`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_license_asset_ruleset(x_amz_target: XAmzTargetUpdateLicenseAssetRulesetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLicenseAssetRulesetErrorBody]`
- **Error**: `UpdateLicenseAssetRulesetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLicenseAssetRulesetOrStr` | `amazon_license_manager/models/enums/x_amz_target_update_license_asset_ruleset.py` |
| `UpdateLicenseAssetRulesetErrorBody` | `amazon_license_manager/errors/update_license_asset_ruleset_error.py` |

