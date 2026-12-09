from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListLicenseAssetRulesetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListLicenseAssetRulesetsError:
    def map(self, status_code: int, content: bytes) -> ListLicenseAssetRulesetsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_license_asset_rulesets_error_mapper: Final[
    ErrorMapper[ListLicenseAssetRulesetsErrorBody]
] = _ListLicenseAssetRulesetsError()
