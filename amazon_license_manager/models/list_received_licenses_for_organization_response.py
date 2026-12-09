from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .granted_license import GrantedLicense, GrantedLicenseDict


class ListReceivedLicensesForOrganizationResponse(SdkBaseModel):
    licenses: Optional[list[GrantedLicense]] = Field(default=UNSET, alias="Licenses")
    """Lists the licenses the organization has received."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListReceivedLicensesForOrganizationResponseDict(TypedDict):
    licenses: NotRequired[list[GrantedLicenseDict]]
    next_token: NotRequired[str]
