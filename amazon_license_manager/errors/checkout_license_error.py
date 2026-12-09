from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CheckoutLicenseErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CheckoutLicenseError:
    def map(self, status_code: int, content: bytes) -> CheckoutLicenseErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


checkout_license_error_mapper: Final[ErrorMapper[CheckoutLicenseErrorBody]] = _CheckoutLicenseError()
