from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLicenseConversionTaskErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLicenseConversionTaskError:
    def map(self, status_code: int, content: bytes) -> GetLicenseConversionTaskErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_license_conversion_task_error_mapper: Final[
    ErrorMapper[GetLicenseConversionTaskErrorBody]
] = _GetLicenseConversionTaskError()
