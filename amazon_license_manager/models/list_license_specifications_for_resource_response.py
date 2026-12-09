from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_specification import LicenseSpecification, LicenseSpecificationDict


class ListLicenseSpecificationsForResourceResponse(SdkBaseModel):
    license_specifications: Optional[list[LicenseSpecification]] = Field(default=UNSET, alias="LicenseSpecifications")
    """License configurations associated with a resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListLicenseSpecificationsForResourceResponseDict(TypedDict):
    license_specifications: NotRequired[list[LicenseSpecificationDict]]
    next_token: NotRequired[str]
