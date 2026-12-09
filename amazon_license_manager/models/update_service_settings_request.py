from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_configuration import OrganizationConfiguration, OrganizationConfigurationDict


class UpdateServiceSettingsRequest(SdkBaseModel):
    s3_bucket_arn: Optional[str] = Field(default=UNSET, alias="S3BucketArn")
    """Amazon Resource Name (ARN) of the Amazon S3 bucket where the License Manager information is stored."""

    sns_topic_arn: Optional[str] = Field(default=UNSET, alias="SnsTopicArn")
    """Amazon Resource Name (ARN) of the Amazon SNS topic used for License Manager alerts."""

    organization_configuration: Optional[OrganizationConfiguration] = Field(
        default=UNSET, alias="OrganizationConfiguration"
    )
    enable_cross_accounts_discovery: Optional[bool] = Field(default=UNSET, alias="EnableCrossAccountsDiscovery")
    """Activates cross-account discovery."""

    enabled_discovery_source_regions: Optional[list[str]] = Field(default=UNSET, alias="EnabledDiscoverySourceRegions")
    """Cross region discovery enabled source regions."""


class UpdateServiceSettingsRequestDict(TypedDict):
    s3_bucket_arn: NotRequired[str]
    sns_topic_arn: NotRequired[str]
    organization_configuration: NotRequired[OrganizationConfigurationDict]
    enable_cross_accounts_discovery: NotRequired[bool]
    enabled_discovery_source_regions: NotRequired[list[str]]
