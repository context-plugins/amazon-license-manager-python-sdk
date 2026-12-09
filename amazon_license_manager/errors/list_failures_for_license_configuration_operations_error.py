from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListFailuresForLicenseConfigurationOperationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListFailuresForLicenseConfigurationOperationsError:
    def map(self, status_code: int, content: bytes) -> ListFailuresForLicenseConfigurationOperationsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_failures_for_license_configuration_operations_error_mapper: Final[
    ErrorMapper[ListFailuresForLicenseConfigurationOperationsErrorBody]
] = _ListFailuresForLicenseConfigurationOperationsError()
