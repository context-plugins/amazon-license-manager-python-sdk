from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AcceptGrantErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AcceptGrantError:
    def map(self, status_code: int, content: bytes) -> AcceptGrantErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


accept_grant_error_mapper: Final[ErrorMapper[AcceptGrantErrorBody]] = _AcceptGrantError()
