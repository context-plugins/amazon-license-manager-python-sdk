from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseManagerUserSubscriptionsResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class LicenseManagerUserSubscriptionsResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
