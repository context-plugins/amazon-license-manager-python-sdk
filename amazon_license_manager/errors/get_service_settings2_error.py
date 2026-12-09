from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException

GetServiceSettings2ErrorBody: TypeAlias = ThrottlingException | InternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _GetServiceSettings2Error:
    def map(self, status_code: int, content: bytes) -> GetServiceSettings2ErrorBody:
        match status_code:
            case 400:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


get_service_settings2_error_mapper: Final[ErrorMapper[GetServiceSettings2ErrorBody]] = _GetServiceSettings2Error()
