from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_license_manager_license_asset_group_api import StatusAwsLicenseManagerLicenseAssetGroupApiOrStr
from .license_asset_group_configuration import LicenseAssetGroupConfiguration, LicenseAssetGroupConfigurationDict
from .license_asset_group_property import LicenseAssetGroupProperty, LicenseAssetGroupPropertyDict


class LicenseAssetGroup(SdkBaseModel):
    name: str = Field(alias="Name")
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

    status: StatusAwsLicenseManagerLicenseAssetGroupApiOrStr = Field(alias="Status")
    """License asset group status."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """License asset group status message."""

    latest_usage_analysis_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestUsageAnalysisTime")
    """Latest usage analysis time."""

    latest_resource_discovery_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="LatestResourceDiscoveryTime"
    )
    """Latest resource discovery time."""


class LicenseAssetGroupDict(TypedDict):
    name: str
    description: NotRequired[str]
    license_asset_group_configurations: NotRequired[list[LicenseAssetGroupConfigurationDict]]
    associated_license_asset_ruleset_arns: list[str]
    properties: NotRequired[list[LicenseAssetGroupPropertyDict]]
    license_asset_group_arn: str
    status: StatusAwsLicenseManagerLicenseAssetGroupApiOrStr
    status_message: NotRequired[str]
    latest_usage_analysis_time: NotRequired[RFC3339DateTime]
    latest_resource_discovery_time: NotRequired[RFC3339DateTime]
