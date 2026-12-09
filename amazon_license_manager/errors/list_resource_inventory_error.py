from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListResourceInventoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListResourceInventoryError:
    def map(self, status_code: int, content: bytes) -> ListResourceInventoryErrorBody:
        match status_code:
            case 400 | 401 | 403 | 424 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_resource_inventory_error_mapper: Final[ErrorMapper[ListResourceInventoryErrorBody]] = _ListResourceInventoryError()
