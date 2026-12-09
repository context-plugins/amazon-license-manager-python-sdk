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

ListLicenseServerEndpointsErrorBody: TypeAlias = (
    LicenseManagerUserSubscriptionsAccessDeniedException | LicenseManagerUserSubscriptionsConflictException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListLicenseServerEndpointsError:
    def map(self, status_code: int, content: bytes) -> ListLicenseServerEndpointsErrorBody:
        match status_code:
            case 400:
                return decode_json[LicenseManagerUserSubscriptionsAccessDeniedException](content)
            case 500:
                return decode_json[LicenseManagerUserSubscriptionsConflictException](content)
            case _:
                return RawError(status_code, content)


list_license_server_endpoints_error_mapper: Final[
    ErrorMapper[ListLicenseServerEndpointsErrorBody]
] = _ListLicenseServerEndpointsError()
