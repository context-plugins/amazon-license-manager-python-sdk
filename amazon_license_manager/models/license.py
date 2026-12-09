from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consumption_configuration import ConsumptionConfiguration, ConsumptionConfigurationDict
from .datetime_range import DatetimeRange, DatetimeRangeDict
from .entitlement import Entitlement, EntitlementDict
from .enums.status_aws_license_manager_license_api import StatusAwsLicenseManagerLicenseApiOrStr
from .issuer_details import IssuerDetails, IssuerDetailsDict
from .metadata import Metadata, MetadataDict


class License(SdkBaseModel):
    license_arn: Optional[str] = Field(default=UNSET, alias="LicenseArn")
    """Amazon Resource Name (ARN) of the license."""

    license_name: Optional[str] = Field(default=UNSET, alias="LicenseName")
    """License name."""

    product_name: Optional[str] = Field(default=UNSET, alias="ProductName")
    """Product name."""

    product_sku: Optional[str] = Field(default=UNSET, alias="ProductSKU")
    """Product SKU."""

    issuer: Optional[IssuerDetails] = Field(default=UNSET, alias="Issuer")
    home_region: Optional[str] = Field(default=UNSET, alias="HomeRegion")
    """Home Region of the license."""

    status: Optional[StatusAwsLicenseManagerLicenseApiOrStr] = Field(default=UNSET, alias="Status")
    """License status."""

    validity: Optional[DatetimeRange] = Field(default=UNSET, alias="Validity")
    beneficiary: Optional[str] = Field(default=UNSET, alias="Beneficiary")
    """License beneficiary."""

    entitlements: Optional[list[Entitlement]] = Field(default=UNSET, alias="Entitlements")
    """License entitlements."""

    consumption_configuration: Optional[ConsumptionConfiguration] = Field(
        default=UNSET, alias="ConsumptionConfiguration"
    )
    license_metadata: Optional[list[Metadata]] = Field(default=UNSET, alias="LicenseMetadata")
    """License metadata."""

    create_time: Optional[str] = Field(default=UNSET, alias="CreateTime")
    """License creation time."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """License version."""


class LicenseDict(TypedDict):
    license_arn: NotRequired[str]
    license_name: NotRequired[str]
    product_name: NotRequired[str]
    product_sku: NotRequired[str]
    issuer: NotRequired[IssuerDetailsDict]
    home_region: NotRequired[str]
    status: NotRequired[StatusAwsLicenseManagerLicenseApiOrStr]
    validity: NotRequired[DatetimeRangeDict]
    beneficiary: NotRequired[str]
    entitlements: NotRequired[list[EntitlementDict]]
    consumption_configuration: NotRequired[ConsumptionConfigurationDict]
    license_metadata: NotRequired[list[MetadataDict]]
    create_time: NotRequired[str]
    version: NotRequired[str]
