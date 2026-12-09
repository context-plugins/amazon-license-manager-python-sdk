from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExtendLicenseConsumptionRequest(SdkBaseModel):
    license_consumption_token: str = Field(alias="LicenseConsumptionToken")
    """License consumption token."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request. Provides an
    error response if you do not have the required permissions."""


class ExtendLicenseConsumptionRequestDict(TypedDict):
    license_consumption_token: str
    dry_run: NotRequired[bool]
