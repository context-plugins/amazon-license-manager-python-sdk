from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLicenseManagerReportGeneratorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLicenseManagerReportGeneratorError:
    def map(self, status_code: int, content: bytes) -> DeleteLicenseManagerReportGeneratorErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_license_manager_report_generator_error_mapper: Final[
    ErrorMapper[DeleteLicenseManagerReportGeneratorErrorBody]
] = _DeleteLicenseManagerReportGeneratorError()
