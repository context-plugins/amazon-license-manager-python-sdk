from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLicenseManagerReportGeneratorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLicenseManagerReportGeneratorError:
    def map(self, status_code: int, content: bytes) -> CreateLicenseManagerReportGeneratorErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_license_manager_report_generator_error_mapper: Final[
    ErrorMapper[CreateLicenseManagerReportGeneratorErrorBody]
] = _CreateLicenseManagerReportGeneratorError()
