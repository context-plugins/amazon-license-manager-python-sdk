from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseManagerUserSubscriptionsConflictExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class LicenseManagerUserSubscriptionsConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
