from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.license_manager_linux_subscriptions_resource_not_found_exception import (
    LicenseManagerLinuxSubscriptionsResourceNotFoundException,
)

DeregisterSubscriptionProviderErrorBody: TypeAlias = (
    LicenseManagerLinuxSubscriptionsResourceNotFoundException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _DeregisterSubscriptionProviderError:
    def map(self, status_code: int, content: bytes) -> DeregisterSubscriptionProviderErrorBody:
        match status_code:
            case 400:
                return decode_json[LicenseManagerLinuxSubscriptionsResourceNotFoundException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


deregister_subscription_provider_error_mapper: Final[
    ErrorMapper[DeregisterSubscriptionProviderErrorBody]
] = _DeregisterSubscriptionProviderError()
