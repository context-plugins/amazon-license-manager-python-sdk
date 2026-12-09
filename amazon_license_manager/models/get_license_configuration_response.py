from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_discovery_information import AutomatedDiscoveryInformation, AutomatedDiscoveryInformationDict
from .consumed_license_summary import ConsumedLicenseSummary, ConsumedLicenseSummaryDict
from .enums.license_counting_type_get_license_configuration_response import (
    LicenseCountingTypeGetLicenseConfigurationResponseOrStr,
)
from .managed_resource_summary import ManagedResourceSummary, ManagedResourceSummaryDict
from .product_information import ProductInformation, ProductInformationDict
from .tag_model import TagModel, TagModelDict


class GetLicenseConfigurationResponse(SdkBaseModel):
    license_configuration_id: Optional[str] = Field(default=UNSET, alias="LicenseConfigurationId")
    """Unique ID for the license configuration."""

    license_configuration_arn: Optional[str] = Field(default=UNSET, alias="LicenseConfigurationArn")
    """Amazon Resource Name (ARN) of the license configuration."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Name of the license configuration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Description of the license configuration."""

    license_counting_type: Optional[LicenseCountingTypeGetLicenseConfigurationResponseOrStr] = Field(
        default=UNSET, alias="LicenseCountingType"
    )
    """Dimension for which the licenses are counted."""

    license_rules: Optional[list[str]] = Field(default=UNSET, alias="LicenseRules")
    """License rules."""

    license_count: Optional[int] = Field(default=UNSET, alias="LicenseCount")
    """Number of available licenses."""

    license_count_hard_limit: Optional[bool] = Field(default=UNSET, alias="LicenseCountHardLimit")
    """Sets the number of available licenses as a hard limit."""

    consumed_licenses: Optional[int] = Field(default=UNSET, alias="ConsumedLicenses")
    """Number of licenses assigned to resources."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """License configuration status."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="OwnerAccountId")
    """Account ID of the owner of the license configuration."""

    consumed_license_summary_list: Optional[list[ConsumedLicenseSummary]] = Field(
        default=UNSET, alias="ConsumedLicenseSummaryList"
    )
    """Summaries of the licenses consumed by resources."""

    managed_resource_summary_list: Optional[list[ManagedResourceSummary]] = Field(
        default=UNSET, alias="ManagedResourceSummaryList"
    )
    """Summaries of the managed resources."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Tags for the license configuration."""

    product_information_list: Optional[list[ProductInformation]] = Field(default=UNSET, alias="ProductInformationList")
    """Product information."""

    automated_discovery_information: Optional[AutomatedDiscoveryInformation] = Field(
        default=UNSET, alias="AutomatedDiscoveryInformation"
    )
    disassociate_when_not_found: Optional[bool] = Field(default=UNSET, alias="DisassociateWhenNotFound")
    """When true, disassociates a resource when software is uninstalled."""

    license_expiry: Optional[int] = Field(default=UNSET, alias="LicenseExpiry")
    """License Expiry."""


class GetLicenseConfigurationResponseDict(TypedDict):
    license_configuration_id: NotRequired[str]
    license_configuration_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    license_counting_type: NotRequired[LicenseCountingTypeGetLicenseConfigurationResponseOrStr]
    license_rules: NotRequired[list[str]]
    license_count: NotRequired[int]
    license_count_hard_limit: NotRequired[bool]
    consumed_licenses: NotRequired[int]
    status: NotRequired[str]
    owner_account_id: NotRequired[str]
    consumed_license_summary_list: NotRequired[list[ConsumedLicenseSummaryDict]]
    managed_resource_summary_list: NotRequired[list[ManagedResourceSummaryDict]]
    tags: NotRequired[list[TagModelDict]]
    product_information_list: NotRequired[list[ProductInformationDict]]
    automated_discovery_information: NotRequired[AutomatedDiscoveryInformationDict]
    disassociate_when_not_found: NotRequired[bool]
    license_expiry: NotRequired[int]
