from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateServiceSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateServiceSettingsError:
    def map(self, status_code: int, content: bytes) -> UpdateServiceSettingsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_service_settings_error_mapper: Final[ErrorMapper[UpdateServiceSettingsErrorBody]] = _UpdateServiceSettingsError()
