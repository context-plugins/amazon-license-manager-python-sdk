from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetGrantErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetGrantError:
    def map(self, status_code: int, content: bytes) -> GetGrantErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_grant_error_mapper: Final[ErrorMapper[GetGrantErrorBody]] = _GetGrantError()
