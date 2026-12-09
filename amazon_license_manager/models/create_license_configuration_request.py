from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.license_counting_type import LicenseCountingTypeOrStr
from .product_information import ProductInformation, ProductInformationDict
from .tag_model import TagModel, TagModelDict


class CreateLicenseConfigurationRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """Name of the license configuration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Description of the license configuration."""

    license_counting_type: LicenseCountingTypeOrStr = Field(alias="LicenseCountingType")
    """Dimension used to track the license inventory."""

    license_count: Optional[int] = Field(default=UNSET, alias="LicenseCount")
    """Number of licenses managed by the license configuration."""

    license_count_hard_limit: Optional[bool] = Field(default=UNSET, alias="LicenseCountHardLimit")
    """Indicates whether hard or soft license enforcement is used. Exceeding a hard limit blocks the launch of new
    instances."""

    license_rules: Optional[list[str]] = Field(default=UNSET, alias="LicenseRules")
    """License rules. The syntax is #name=value (for example, #allowedTenancy=EC2-DedicatedHost). The available rules
    vary by dimension, as follows. Cores dimension: allowedTenancy | licenseAffinityToHost | maximumCores | minimumCores
    Instances dimension: allowedTenancy | maximumVcpus | minimumVcpus Sockets dimension: allowedTenancy |
    licenseAffinityToHost | maximumSockets | minimumSockets vCPUs dimension: allowedTenancy | honorVcpuOptimization |
    maximumVcpus | minimumVcpus The unit for licenseAffinityToHost is days and the range is 1 to 180. The possible
    values for allowedTenancy are EC2-Default, EC"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Tags to add to the license configuration."""

    disassociate_when_not_found: Optional[bool] = Field(default=UNSET, alias="DisassociateWhenNotFound")
    """When true, disassociates a resource when software is uninstalled."""

    product_information_list: Optional[list[ProductInformation]] = Field(default=UNSET, alias="ProductInformationList")
    """Product information."""

    license_expiry: Optional[int] = Field(default=UNSET, alias="LicenseExpiry")
    """License configuration expiry."""


class CreateLicenseConfigurationRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    license_counting_type: LicenseCountingTypeOrStr
    license_count: NotRequired[int]
    license_count_hard_limit: NotRequired[bool]
    license_rules: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    disassociate_when_not_found: NotRequired[bool]
    product_information_list: NotRequired[list[ProductInformationDict]]
    license_expiry: NotRequired[int]
