from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLicenseAssetRulesetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLicenseAssetRulesetError:
    def map(self, status_code: int, content: bytes) -> GetLicenseAssetRulesetErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_license_asset_ruleset_error_mapper: Final[
    ErrorMapper[GetLicenseAssetRulesetErrorBody]
] = _GetLicenseAssetRulesetError()
