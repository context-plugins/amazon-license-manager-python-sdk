from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListLicenseConfigurationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListLicenseConfigurationsError:
    def map(self, status_code: int, content: bytes) -> ListLicenseConfigurationsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_license_configurations_error_mapper: Final[
    ErrorMapper[ListLicenseConfigurationsErrorBody]
] = _ListLicenseConfigurationsError()
