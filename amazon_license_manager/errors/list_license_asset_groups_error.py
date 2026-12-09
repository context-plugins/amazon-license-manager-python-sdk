from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListLicenseAssetGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListLicenseAssetGroupsError:
    def map(self, status_code: int, content: bytes) -> ListLicenseAssetGroupsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_license_asset_groups_error_mapper: Final[
    ErrorMapper[ListLicenseAssetGroupsErrorBody]
] = _ListLicenseAssetGroupsError()
