from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.license_manager_user_subscriptions_resource_not_found_exception import (
    LicenseManagerUserSubscriptionsResourceNotFoundException,
)
from ..models.license_manager_user_subscriptions_validation_exception import (
    LicenseManagerUserSubscriptionsValidationException,
)

ListTagsForResource1ErrorBody: TypeAlias = (
    LicenseManagerUserSubscriptionsValidationException
    | LicenseManagerUserSubscriptionsResourceNotFoundException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListTagsForResource1Error:
    def map(self, status_code: int, content: bytes) -> ListTagsForResource1ErrorBody:
        match status_code:
            case 400:
                return decode_json[LicenseManagerUserSubscriptionsValidationException](content)
            case 404:
                return decode_json[LicenseManagerUserSubscriptionsResourceNotFoundException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


list_tags_for_resource1_error_mapper: Final[ErrorMapper[ListTagsForResource1ErrorBody]] = _ListTagsForResource1Error()
