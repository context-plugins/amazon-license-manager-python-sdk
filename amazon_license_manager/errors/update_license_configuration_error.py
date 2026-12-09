from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLicenseConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLicenseConfigurationError:
    def map(self, status_code: int, content: bytes) -> UpdateLicenseConfigurationErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_license_configuration_error_mapper: Final[
    ErrorMapper[UpdateLicenseConfigurationErrorBody]
] = _UpdateLicenseConfigurationError()
