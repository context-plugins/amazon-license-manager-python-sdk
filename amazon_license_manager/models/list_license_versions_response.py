from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_aws_license_manager_operations_api import (
    LicenseAwsLicenseManagerOperationsApi,
    LicenseAwsLicenseManagerOperationsApiDict,
)


class ListLicenseVersionsResponse(SdkBaseModel):
    licenses: Optional[list[LicenseAwsLicenseManagerOperationsApi]] = Field(default=UNSET, alias="Licenses")
    """License details."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListLicenseVersionsResponseDict(TypedDict):
    licenses: NotRequired[list[LicenseAwsLicenseManagerOperationsApiDict]]
    next_token: NotRequired[str]
