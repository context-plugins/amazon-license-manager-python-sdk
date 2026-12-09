from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseManagerUserSubscriptionsConflictException(SdkBaseModel):
    message: Optional[str] = UNSET


class LicenseManagerUserSubscriptionsConflictExceptionDict(TypedDict):
    message: NotRequired[str]
