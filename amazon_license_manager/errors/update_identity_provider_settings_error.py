from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.license_manager_user_subscriptions_access_denied_exception import (
    LicenseManagerUserSubscriptionsAccessDeniedException,
)

UpdateIdentityProviderSettingsErrorBody: TypeAlias = (
    LicenseManagerUserSubscriptionsAccessDeniedException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateIdentityProviderSettingsError:
    def map(self, status_code: int, content: bytes) -> UpdateIdentityProviderSettingsErrorBody:
        match status_code:
            case 400:
                return decode_json[LicenseManagerUserSubscriptionsAccessDeniedException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


update_identity_provider_settings_error_mapper: Final[
    ErrorMapper[UpdateIdentityProviderSettingsErrorBody]
] = _UpdateIdentityProviderSettingsError()
