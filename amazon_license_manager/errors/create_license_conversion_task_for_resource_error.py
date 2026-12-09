from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLicenseConversionTaskForResourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLicenseConversionTaskForResourceError:
    def map(self, status_code: int, content: bytes) -> CreateLicenseConversionTaskForResourceErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_license_conversion_task_for_resource_error_mapper: Final[
    ErrorMapper[CreateLicenseConversionTaskForResourceErrorBody]
] = _CreateLicenseConversionTaskForResourceError()
