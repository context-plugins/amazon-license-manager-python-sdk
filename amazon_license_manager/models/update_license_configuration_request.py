from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.license_configuration_status import LicenseConfigurationStatusOrStr
from .product_information import ProductInformation, ProductInformationDict


class UpdateLicenseConfigurationRequest(SdkBaseModel):
    license_configuration_arn: str = Field(alias="LicenseConfigurationArn")
    """Amazon Resource Name (ARN) of the license configuration."""

    license_configuration_status: Optional[LicenseConfigurationStatusOrStr] = Field(
        default=UNSET, alias="LicenseConfigurationStatus"
    )
    """New status of the license configuration."""

    license_rules: Optional[list[str]] = Field(default=UNSET, alias="LicenseRules")
    """New license rule. The only rule that you can add after you create a license configuration is
    licenseAffinityToHost."""

    license_count: Optional[int] = Field(default=UNSET, alias="LicenseCount")
    """New number of licenses managed by the license configuration."""

    license_count_hard_limit: Optional[bool] = Field(default=UNSET, alias="LicenseCountHardLimit")
    """New hard limit of the number of available licenses."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """New name of the license configuration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """New description of the license configuration."""

    product_information_list: Optional[list[ProductInformation]] = Field(default=UNSET, alias="ProductInformationList")
    """New product information."""

    disassociate_when_not_found: Optional[bool] = Field(default=UNSET, alias="DisassociateWhenNotFound")
    """When true, disassociates a resource when software is uninstalled."""

    license_expiry: Optional[int] = Field(default=UNSET, alias="LicenseExpiry")
    """License configuration expiry time."""


class UpdateLicenseConfigurationRequestDict(TypedDict):
    license_configuration_arn: str
    license_configuration_status: NotRequired[LicenseConfigurationStatusOrStr]
    license_rules: NotRequired[list[str]]
    license_count: NotRequired[int]
    license_count_hard_limit: NotRequired[bool]
    name: NotRequired[str]
    description: NotRequired[str]
    product_information_list: NotRequired[list[ProductInformationDict]]
    disassociate_when_not_found: NotRequired[bool]
    license_expiry: NotRequired[int]
