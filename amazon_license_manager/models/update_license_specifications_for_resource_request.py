from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_specification import LicenseSpecification, LicenseSpecificationDict


class UpdateLicenseSpecificationsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """Amazon Resource Name (ARN) of the Amazon Web Services resource."""

    add_license_specifications: Optional[list[LicenseSpecification]] = Field(
        default=UNSET, alias="AddLicenseSpecifications"
    )
    """ARNs of the license configurations to add."""

    remove_license_specifications: Optional[list[LicenseSpecification]] = Field(
        default=UNSET, alias="RemoveLicenseSpecifications"
    )
    """ARNs of the license configurations to remove."""


class UpdateLicenseSpecificationsForResourceRequestDict(TypedDict):
    resource_arn: str
    add_license_specifications: NotRequired[list[LicenseSpecificationDict]]
    remove_license_specifications: NotRequired[list[LicenseSpecificationDict]]
