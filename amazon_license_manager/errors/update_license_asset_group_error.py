from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLicenseAssetGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLicenseAssetGroupError:
    def map(self, status_code: int, content: bytes) -> UpdateLicenseAssetGroupErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_license_asset_group_error_mapper: Final[
    ErrorMapper[UpdateLicenseAssetGroupErrorBody]
] = _UpdateLicenseAssetGroupError()
