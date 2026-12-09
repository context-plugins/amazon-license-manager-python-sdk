from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CheckoutBorrowLicenseErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CheckoutBorrowLicenseError:
    def map(self, status_code: int, content: bytes) -> CheckoutBorrowLicenseErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


checkout_borrow_license_error_mapper: Final[ErrorMapper[CheckoutBorrowLicenseErrorBody]] = _CheckoutBorrowLicenseError()
