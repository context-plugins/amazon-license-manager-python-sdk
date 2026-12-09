from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLicenseConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLicenseConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateLicenseConfigurationErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_license_configuration_error_mapper: Final[
    ErrorMapper[CreateLicenseConfigurationErrorBody]
] = _CreateLicenseConfigurationError()
