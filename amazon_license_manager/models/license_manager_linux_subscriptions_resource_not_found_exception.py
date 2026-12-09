from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseManagerLinuxSubscriptionsResourceNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET


class LicenseManagerLinuxSubscriptionsResourceNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
