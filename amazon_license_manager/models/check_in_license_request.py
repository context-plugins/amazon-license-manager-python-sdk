from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CheckInLicenseRequest(SdkBaseModel):
    license_consumption_token: str = Field(alias="LicenseConsumptionToken")
    """License consumption token."""

    beneficiary: Optional[str] = Field(default=UNSET, alias="Beneficiary")
    """License beneficiary."""


class CheckInLicenseRequestDict(TypedDict):
    license_consumption_token: str
    beneficiary: NotRequired[str]
