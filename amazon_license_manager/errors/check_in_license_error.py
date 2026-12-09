from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CheckInLicenseErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CheckInLicenseError:
    def map(self, status_code: int, content: bytes) -> CheckInLicenseErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


check_in_license_error_mapper: Final[ErrorMapper[CheckInLicenseErrorBody]] = _CheckInLicenseError()
