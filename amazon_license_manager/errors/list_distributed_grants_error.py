from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDistributedGrantsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDistributedGrantsError:
    def map(self, status_code: int, content: bytes) -> ListDistributedGrantsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_distributed_grants_error_mapper: Final[ErrorMapper[ListDistributedGrantsErrorBody]] = _ListDistributedGrantsError()
