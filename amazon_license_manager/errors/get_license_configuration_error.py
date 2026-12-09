from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLicenseConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLicenseConfigurationError:
    def map(self, status_code: int, content: bytes) -> GetLicenseConfigurationErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_license_configuration_error_mapper: Final[
    ErrorMapper[GetLicenseConfigurationErrorBody]
] = _GetLicenseConfigurationError()
