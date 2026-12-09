from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLicenseManagerReportGeneratorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLicenseManagerReportGeneratorError:
    def map(self, status_code: int, content: bytes) -> UpdateLicenseManagerReportGeneratorErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_license_manager_report_generator_error_mapper: Final[
    ErrorMapper[UpdateLicenseManagerReportGeneratorErrorBody]
] = _UpdateLicenseManagerReportGeneratorError()
