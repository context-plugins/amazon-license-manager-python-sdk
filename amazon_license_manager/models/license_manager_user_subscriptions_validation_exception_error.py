from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseManagerUserSubscriptionsValidationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class LicenseManagerUserSubscriptionsValidationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
