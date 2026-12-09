from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExtendLicenseConsumptionResponse(SdkBaseModel):
    license_consumption_token: Optional[str] = Field(default=UNSET, alias="LicenseConsumptionToken")
    """License consumption token."""

    expiration: Optional[str] = Field(default=UNSET, alias="Expiration")
    """Date and time at which the license consumption expires."""


class ExtendLicenseConsumptionResponseDict(TypedDict):
    license_consumption_token: NotRequired[str]
    expiration: NotRequired[str]
