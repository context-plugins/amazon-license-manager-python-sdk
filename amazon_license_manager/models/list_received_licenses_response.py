from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .granted_license import GrantedLicense, GrantedLicenseDict


class ListReceivedLicensesResponse(SdkBaseModel):
    licenses: Optional[list[GrantedLicense]] = Field(default=UNSET, alias="Licenses")
    """Received license details."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListReceivedLicensesResponseDict(TypedDict):
    licenses: NotRequired[list[GrantedLicenseDict]]
    next_token: NotRequired[str]
