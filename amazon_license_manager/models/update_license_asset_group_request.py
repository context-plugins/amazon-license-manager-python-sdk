from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_update_license_asset_group_request import StatusUpdateLicenseAssetGroupRequestOrStr
from .license_asset_group_configuration import LicenseAssetGroupConfiguration, LicenseAssetGroupConfigurationDict
from .license_asset_group_property import LicenseAssetGroupProperty, LicenseAssetGroupPropertyDict


class UpdateLicenseAssetGroupRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """License asset group name."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """License asset group description."""

    license_asset_group_configurations: Optional[list[LicenseAssetGroupConfiguration]] = Field(
        default=UNSET, alias="LicenseAssetGroupConfigurations"
    )
    """License asset group configurations."""

    associated_license_asset_ruleset_arns: list[str] = Field(alias="AssociatedLicenseAssetRulesetARNs")
    """ARNs of associated license asset rulesets."""

    properties: Optional[list[LicenseAssetGroupProperty]] = Field(default=UNSET, alias="Properties")
    """License asset group properties."""

    license_asset_group_arn: str = Field(alias="LicenseAssetGroupArn")
    """Amazon Resource Name (ARN) of the license asset group."""

    status: Optional[StatusUpdateLicenseAssetGroupRequestOrStr] = Field(default=UNSET, alias="Status")
    """License asset group status. The possible values are ACTIVE | DISABLED."""

    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class UpdateLicenseAssetGroupRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    license_asset_group_configurations: NotRequired[list[LicenseAssetGroupConfigurationDict]]
    associated_license_asset_ruleset_arns: list[str]
    properties: NotRequired[list[LicenseAssetGroupPropertyDict]]
    license_asset_group_arn: str
    status: NotRequired[StatusUpdateLicenseAssetGroupRequestOrStr]
    client_token: str
