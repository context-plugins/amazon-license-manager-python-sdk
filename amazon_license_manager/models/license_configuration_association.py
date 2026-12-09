from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type_aws_license_manager_operations_api import ResourceTypeAwsLicenseManagerOperationsApiOrStr


class LicenseConfigurationAssociation(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """Amazon Resource Name (ARN) of the resource."""

    resource_type: Optional[ResourceTypeAwsLicenseManagerOperationsApiOrStr] = Field(
        default=UNSET, alias="ResourceType"
    )
    """Type of server resource."""

    resource_owner_id: Optional[str] = Field(default=UNSET, alias="ResourceOwnerId")
    """ID of the Amazon Web Services account that owns the resource consuming licenses."""

    association_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AssociationTime")
    """Time when the license configuration was associated with the resource."""

    ami_association_scope: Optional[str] = Field(default=UNSET, alias="AmiAssociationScope")
    """Scope of AMI associations. The possible value is cross-account."""


class LicenseConfigurationAssociationDict(TypedDict):
    resource_arn: NotRequired[str]
    resource_type: NotRequired[ResourceTypeAwsLicenseManagerOperationsApiOrStr]
    resource_owner_id: NotRequired[str]
    association_time: NotRequired[RFC3339DateTime]
    ami_association_scope: NotRequired[str]
