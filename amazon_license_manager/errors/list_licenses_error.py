from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListLicensesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListLicensesError:
    def map(self, status_code: int, content: bytes) -> ListLicensesErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_licenses_error_mapper: Final[ErrorMapper[ListLicensesErrorBody]] = _ListLicensesError()
