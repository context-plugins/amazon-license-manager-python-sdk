from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.grant_status import GrantStatusOrStr
from .enums.grant_type_grant import GrantTypeGrantOrStr
from .enums.granted_operation import GrantedOperationOrStr
from .options import Options, OptionsDict


class Grant(SdkBaseModel):
    grant_arn: str = Field(alias="GrantArn")
    """Amazon Resource Name (ARN) of the grant."""

    grant_name: str = Field(alias="GrantName")
    """Grant name."""

    parent_arn: str = Field(alias="ParentArn")
    """Parent ARN."""

    license_arn: str = Field(alias="LicenseArn")
    """License ARN."""

    grantee_principal_arn: str = Field(alias="GranteePrincipalArn")
    """The grantee principal ARN."""

    home_region: str = Field(alias="HomeRegion")
    """Home Region of the grant."""

    grant_status: GrantStatusOrStr = Field(alias="GrantStatus")
    """Grant status."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """Grant status reason."""

    version: str = Field(alias="Version")
    """Grant version."""

    granted_operations: list[GrantedOperationOrStr] = Field(alias="GrantedOperations")
    """Granted operations."""

    options: Optional[Options] = Field(default=UNSET, alias="Options")
    grant_type: Optional[GrantTypeGrantOrStr] = Field(default=UNSET, alias="GrantType")
    """The type of the grant. Valid values: BuyerGrant - Grants the entitlement to use the license. DelegateGrant -
    Gives the grantee read-only visibility into the licenses and grants distributed to buyers, with no entitlement to
    use them."""


class GrantDict(TypedDict):
    grant_arn: str
    grant_name: str
    parent_arn: str
    license_arn: str
    grantee_principal_arn: str
    home_region: str
    grant_status: GrantStatusOrStr
    status_reason: NotRequired[str]
    version: str
    granted_operations: list[GrantedOperationOrStr]
    options: NotRequired[OptionsDict]
    grant_type: NotRequired[GrantTypeGrantOrStr]
