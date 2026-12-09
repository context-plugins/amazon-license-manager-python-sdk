from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseSpecification(SdkBaseModel):
    license_configuration_arn: str = Field(alias="LicenseConfigurationArn")
    """Amazon Resource Name (ARN) of the license configuration."""

    ami_association_scope: Optional[str] = Field(default=UNSET, alias="AmiAssociationScope")
    """Scope of AMI associations. The possible value is cross-account."""


class LicenseSpecificationDict(TypedDict):
    license_configuration_arn: str
    ami_association_scope: NotRequired[str]
