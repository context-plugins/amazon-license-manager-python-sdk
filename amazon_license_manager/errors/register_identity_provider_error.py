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

RegisterIdentityProviderErrorBody: TypeAlias = (
    LicenseManagerUserSubscriptionsAccessDeniedException
    | LicenseManagerUserSubscriptionsResourceNotFoundException
    | LicenseManagerUserSubscriptionsConflictException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _RegisterIdentityProviderError:
    def map(self, status_code: int, content: bytes) -> RegisterIdentityProviderErrorBody:
        match status_code:
            case 400:
                return decode_json[LicenseManagerUserSubscriptionsAccessDeniedException](content)
            case 404:
                return decode_json[LicenseManagerUserSubscriptionsResourceNotFoundException](content)
            case 500:
                return decode_json[LicenseManagerUserSubscriptionsConflictException](content)
            case _:
                return RawError(status_code, content)


register_identity_provider_error_mapper: Final[
    ErrorMapper[RegisterIdentityProviderErrorBody]
] = _RegisterIdentityProviderError()
