from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.license_manager_user_subscriptions_access_denied_exception import (
    LicenseManagerUserSubscriptionsAccessDeniedException,
)
from ..models.license_manager_user_subscriptions_conflict_exception import (
    LicenseManagerUserSubscriptionsConflictException,
)
from ..models.license_manager_user_subscriptions_resource_not_found_exception import (
    LicenseManagerUserSubscriptionsResourceNotFoundException,
)

CreateLicenseServerEndpointErrorBody: TypeAlias = (
    LicenseManagerUserSubscriptionsAccessDeniedException
    | LicenseManagerUserSubscriptionsResourceNotFoundException
    | LicenseManagerUserSubscriptionsConflictException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateLicenseServerEndpointError:
    def map(self, status_code: int, content: bytes) -> CreateLicenseServerEndpointErrorBody:
        match status_code:
            case 400:
                return decode_json[LicenseManagerUserSubscriptionsAccessDeniedException](content)
            case 404:
                return decode_json[LicenseManagerUserSubscriptionsResourceNotFoundException](content)
            case 500:
                return decode_json[LicenseManagerUserSubscriptionsConflictException](content)
            case _:
                return RawError(status_code, content)


create_license_server_endpoint_error_mapper: Final[
    ErrorMapper[CreateLicenseServerEndpointErrorBody]
] = _CreateLicenseServerEndpointError()
