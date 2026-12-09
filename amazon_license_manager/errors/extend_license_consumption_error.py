from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExtendLicenseConsumptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExtendLicenseConsumptionError:
    def map(self, status_code: int, content: bytes) -> ExtendLicenseConsumptionErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


extend_license_consumption_error_mapper: Final[
    ErrorMapper[ExtendLicenseConsumptionErrorBody]
] = _ExtendLicenseConsumptionError()
