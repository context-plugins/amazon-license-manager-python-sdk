from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consumption_configuration import ConsumptionConfiguration, ConsumptionConfigurationDict
from .datetime_range import DatetimeRange, DatetimeRangeDict
from .entitlement import Entitlement, EntitlementDict
from .issuer import Issuer, IssuerDict
from .metadata import Metadata, MetadataDict
from .tag_model import TagModel, TagModelDict


class CreateLicenseRequest(SdkBaseModel):
    license_name: str = Field(alias="LicenseName")
    """License name."""

    product_name: str = Field(alias="ProductName")
    """Product name."""

    product_sku: str = Field(alias="ProductSKU")
    """Product SKU."""

    issuer: Issuer = Field(alias="Issuer")
    home_region: str = Field(alias="HomeRegion")
    """Home Region for the license."""

    validity: DatetimeRange = Field(alias="Validity")
    entitlements: list[Entitlement] = Field(alias="Entitlements")
    """License entitlements."""

    beneficiary: str = Field(alias="Beneficiary")
    """License beneficiary."""

    consumption_configuration: ConsumptionConfiguration = Field(alias="ConsumptionConfiguration")
    license_metadata: Optional[list[Metadata]] = Field(default=UNSET, alias="LicenseMetadata")
    """Information about the license."""

    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Tags to add to the license. For more information about tagging support in License Manager, see the TagResource
    operation."""


class CreateLicenseRequestDict(TypedDict):
    license_name: str
    product_name: str
    product_sku: str
    issuer: IssuerDict
    home_region: str
    validity: DatetimeRangeDict
    entitlements: list[EntitlementDict]
    beneficiary: str
    consumption_configuration: ConsumptionConfigurationDict
    license_metadata: NotRequired[list[MetadataDict]]
    client_token: str
    tags: NotRequired[list[TagModelDict]]
