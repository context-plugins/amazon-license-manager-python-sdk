from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListReceivedGrantsForOrganizationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListReceivedGrantsForOrganizationError:
    def map(self, status_code: int, content: bytes) -> ListReceivedGrantsForOrganizationErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_received_grants_for_organization_error_mapper: Final[
    ErrorMapper[ListReceivedGrantsForOrganizationErrorBody]
] = _ListReceivedGrantsForOrganizationError()
