from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allowed_operation import AllowedOperationOrStr
from .enums.grant_type import GrantTypeOrStr
from .options import Options, OptionsDict
from .tag_model import TagModel, TagModelDict


class CreateGrantRequest(SdkBaseModel):
    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    grant_name: str = Field(alias="GrantName")
    """Grant name."""

    license_arn: str = Field(alias="LicenseArn")
    """Amazon Resource Name (ARN) of the license."""

    principals: list[str] = Field(alias="Principals")
    """The grant principals. You can specify one of the following as an Amazon Resource Name (ARN): An Amazon Web
    Services account, which includes only the account specified. An organizational unit (OU), which includes all
    accounts in the OU. An organization, which will include all accounts across your organization."""

    home_region: str = Field(alias="HomeRegion")
    """Home Region of the grant."""

    allowed_operations: list[AllowedOperationOrStr] = Field(alias="AllowedOperations")
    """Allowed operations for the grant."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Tags to add to the grant. For more information about tagging support in License Manager, see the TagResource
    operation."""

    grant_type: Optional[GrantTypeOrStr] = Field(default=UNSET, alias="GrantType")
    """The type of grant to create. For more information about each type, see the preceding description of this
    operation. Valid values: BuyerGrant - The default grant type if you don't specify a value. Conveys the entitlement
    to use the license. DelegateGrant - Gives the grantee read-only visibility into the licenses and grants that you
    have distributed to buyers, with no entitlement to use them."""

    options: Optional[Options] = Field(default=UNSET, alias="Options")


class CreateGrantRequestDict(TypedDict):
    client_token: str
    grant_name: str
    license_arn: str
    principals: list[str]
    home_region: str
    allowed_operations: list[AllowedOperationOrStr]
    tags: NotRequired[list[TagModelDict]]
    grant_type: NotRequired[GrantTypeOrStr]
    options: NotRequired[OptionsDict]
