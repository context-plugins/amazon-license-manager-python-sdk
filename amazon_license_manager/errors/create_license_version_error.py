from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLicenseVersionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLicenseVersionError:
    def map(self, status_code: int, content: bytes) -> CreateLicenseVersionErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_license_version_error_mapper: Final[ErrorMapper[CreateLicenseVersionErrorBody]] = _CreateLicenseVersionError()
