from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLicenseSpecificationsForResourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLicenseSpecificationsForResourceError:
    def map(self, status_code: int, content: bytes) -> UpdateLicenseSpecificationsForResourceErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 412 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_license_specifications_for_resource_error_mapper: Final[
    ErrorMapper[UpdateLicenseSpecificationsForResourceErrorBody]
] = _UpdateLicenseSpecificationsForResourceError()
