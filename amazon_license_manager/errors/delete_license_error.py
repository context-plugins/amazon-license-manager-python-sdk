from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLicenseErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLicenseError:
    def map(self, status_code: int, content: bytes) -> DeleteLicenseErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_license_error_mapper: Final[ErrorMapper[DeleteLicenseErrorBody]] = _DeleteLicenseError()
