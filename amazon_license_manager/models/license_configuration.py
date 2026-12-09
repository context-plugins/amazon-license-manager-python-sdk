from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_discovery_information import AutomatedDiscoveryInformation, AutomatedDiscoveryInformationDict
from .consumed_license_summary import ConsumedLicenseSummary, ConsumedLicenseSummaryDict
from .enums.license_counting_type_license_configuration import LicenseCountingTypeLicenseConfigurationOrStr
from .managed_resource_summary import ManagedResourceSummary, ManagedResourceSummaryDict
from .product_information import ProductInformation, ProductInformationDict


class LicenseConfiguration(SdkBaseModel):
    license_configuration_id: Optional[str] = Field(default=UNSET, alias="LicenseConfigurationId")
    """Unique ID of the license configuration."""

    license_configuration_arn: Optional[str] = Field(default=UNSET, alias="LicenseConfigurationArn")
    """Amazon Resource Name (ARN) of the license configuration."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Name of the license configuration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Description of the license configuration."""

    license_counting_type: Optional[LicenseCountingTypeLicenseConfigurationOrStr] = Field(
        default=UNSET, alias="LicenseCountingType"
    )
    """Dimension to use to track the license inventory."""

    license_rules: Optional[list[str]] = Field(default=UNSET, alias="LicenseRules")
    """License rules."""

    license_count: Optional[int] = Field(default=UNSET, alias="LicenseCount")
    """Number of licenses managed by the license configuration."""

    license_count_hard_limit: Optional[bool] = Field(default=UNSET, alias="LicenseCountHardLimit")
    """Number of available licenses as a hard limit."""

    disassociate_when_not_found: Optional[bool] = Field(default=UNSET, alias="DisassociateWhenNotFound")
    """When true, disassociates a resource when software is uninstalled."""

    consumed_licenses: Optional[int] = Field(default=UNSET, alias="ConsumedLicenses")
    """Number of licenses consumed."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Status of the license configuration."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="OwnerAccountId")
    """Account ID of the license configuration's owner."""

    consumed_license_summary_list: Optional[list[ConsumedLicenseSummary]] = Field(
        default=UNSET, alias="ConsumedLicenseSummaryList"
    )
    """Summaries for licenses consumed by various resources."""

    managed_resource_summary_list: Optional[list[ManagedResourceSummary]] = Field(
        default=UNSET, alias="ManagedResourceSummaryList"
    )
    """Summaries for managed resources."""

    product_information_list: Optional[list[ProductInformation]] = Field(default=UNSET, alias="ProductInformationList")
    """Product information."""

    automated_discovery_information: Optional[AutomatedDiscoveryInformation] = Field(
        default=UNSET, alias="AutomatedDiscoveryInformation"
    )
    license_expiry: Optional[int] = Field(default=UNSET, alias="LicenseExpiry")
    """License configuration expiry time in Unix timestamp format."""


class LicenseConfigurationDict(TypedDict):
    license_configuration_id: NotRequired[str]
    license_configuration_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    license_counting_type: NotRequired[LicenseCountingTypeLicenseConfigurationOrStr]
    license_rules: NotRequired[list[str]]
    license_count: NotRequired[int]
    license_count_hard_limit: NotRequired[bool]
    disassociate_when_not_found: NotRequired[bool]
    consumed_licenses: NotRequired[int]
    status: NotRequired[str]
    owner_account_id: NotRequired[str]
    consumed_license_summary_list: NotRequired[list[ConsumedLicenseSummaryDict]]
    managed_resource_summary_list: NotRequired[list[ManagedResourceSummaryDict]]
    product_information_list: NotRequired[list[ProductInformationDict]]
    automated_discovery_information: NotRequired[AutomatedDiscoveryInformationDict]
    license_expiry: NotRequired[int]
