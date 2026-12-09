from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLicenseAssetRulesetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLicenseAssetRulesetError:
    def map(self, status_code: int, content: bytes) -> UpdateLicenseAssetRulesetErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_license_asset_ruleset_error_mapper: Final[
    ErrorMapper[UpdateLicenseAssetRulesetErrorBody]
] = _UpdateLicenseAssetRulesetError()
