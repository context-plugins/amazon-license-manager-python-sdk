from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLicenseAssetRulesetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLicenseAssetRulesetError:
    def map(self, status_code: int, content: bytes) -> DeleteLicenseAssetRulesetErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_license_asset_ruleset_error_mapper: Final[
    ErrorMapper[DeleteLicenseAssetRulesetErrorBody]
] = _DeleteLicenseAssetRulesetError()
