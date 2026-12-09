from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseManagerUserSubscriptionsResourceNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET


class LicenseManagerUserSubscriptionsResourceNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
