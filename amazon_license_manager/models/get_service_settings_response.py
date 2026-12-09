from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_configuration import OrganizationConfiguration, OrganizationConfigurationDict
from .service_status import ServiceStatus, ServiceStatusDict


class GetServiceSettingsResponse(SdkBaseModel):
    s3_bucket_arn: Optional[str] = Field(default=UNSET, alias="S3BucketArn")
    """Regional S3 bucket path for storing reports, license trail event data, discovery data, and so on."""

    sns_topic_arn: Optional[str] = Field(default=UNSET, alias="SnsTopicArn")
    """SNS topic configured to receive notifications from License Manager."""

    organization_configuration: Optional[OrganizationConfiguration] = Field(
        default=UNSET, alias="OrganizationConfiguration"
    )
    enable_cross_accounts_discovery: Optional[bool] = Field(default=UNSET, alias="EnableCrossAccountsDiscovery")
    """Indicates whether cross-account discovery is enabled."""

    license_manager_resource_share_arn: Optional[str] = Field(default=UNSET, alias="LicenseManagerResourceShareArn")
    """Amazon Resource Name (ARN) of the resource share. The License Manager management account provides member accounts
    with access to this share."""

    cross_region_discovery_home_region: Optional[str] = Field(default=UNSET, alias="CrossRegionDiscoveryHomeRegion")
    """Cross region discovery home region."""

    cross_region_discovery_source_regions: Optional[list[str]] = Field(
        default=UNSET, alias="CrossRegionDiscoverySourceRegions"
    )
    """Cross region discovery source regions."""

    service_status: Optional[ServiceStatus] = Field(default=UNSET, alias="ServiceStatus")


class GetServiceSettingsResponseDict(TypedDict):
    s3_bucket_arn: NotRequired[str]
    sns_topic_arn: NotRequired[str]
    organization_configuration: NotRequired[OrganizationConfigurationDict]
    enable_cross_accounts_discovery: NotRequired[bool]
    license_manager_resource_share_arn: NotRequired[str]
    cross_region_discovery_home_region: NotRequired[str]
    cross_region_discovery_source_regions: NotRequired[list[str]]
    service_status: NotRequired[ServiceStatusDict]
