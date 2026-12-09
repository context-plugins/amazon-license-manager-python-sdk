from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license import License, LicenseDict


class ListLicensesResponse(SdkBaseModel):
    licenses: Optional[list[License]] = Field(default=UNSET, alias="Licenses")
    """License details."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListLicensesResponseDict(TypedDict):
    licenses: NotRequired[list[LicenseDict]]
    next_token: NotRequired[str]
