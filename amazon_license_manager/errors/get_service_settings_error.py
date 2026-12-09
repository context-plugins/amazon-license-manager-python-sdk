from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetServiceSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetServiceSettingsError:
    def map(self, status_code: int, content: bytes) -> GetServiceSettingsErrorBody:
        match status_code:
            case 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_service_settings_error_mapper: Final[ErrorMapper[GetServiceSettingsErrorBody]] = _GetServiceSettingsError()
