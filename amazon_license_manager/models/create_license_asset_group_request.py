from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_asset_group_configuration import LicenseAssetGroupConfiguration, LicenseAssetGroupConfigurationDict
from .license_asset_group_property import LicenseAssetGroupProperty, LicenseAssetGroupPropertyDict
from .tag_model import TagModel, TagModelDict


class CreateLicenseAssetGroupRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """License asset group name."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """License asset group description."""

    license_asset_group_configurations: list[LicenseAssetGroupConfiguration] = Field(
        alias="LicenseAssetGroupConfigurations"
    )
    """License asset group configurations."""

    associated_license_asset_ruleset_arns: list[str] = Field(alias="AssociatedLicenseAssetRulesetARNs")
    """ARNs of associated license asset rulesets."""

    properties: Optional[list[LicenseAssetGroupProperty]] = Field(default=UNSET, alias="Properties")
    """License asset group properties."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Tags to add to the license asset group."""

    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class CreateLicenseAssetGroupRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    license_asset_group_configurations: list[LicenseAssetGroupConfigurationDict]
    associated_license_asset_ruleset_arns: list[str]
    properties: NotRequired[list[LicenseAssetGroupPropertyDict]]
    tags: NotRequired[list[TagModelDict]]
    client_token: str
