from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.license_manager_user_subscriptions_resource_not_found_exception import (
    LicenseManagerUserSubscriptionsResourceNotFoundException,
)

UntagResource1ErrorBody: TypeAlias = (
    LicenseManagerUserSubscriptionsResourceNotFoundException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _UntagResource1Error:
    def map(self, status_code: int, content: bytes) -> UntagResource1ErrorBody:
        match status_code:
            case 404:
                return decode_json[LicenseManagerUserSubscriptionsResourceNotFoundException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


untag_resource1_error_mapper: Final[ErrorMapper[UntagResource1ErrorBody]] = _UntagResource1Error()
