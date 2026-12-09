from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consumption_configuration import ConsumptionConfiguration, ConsumptionConfigurationDict
from .datetime_range import DatetimeRange, DatetimeRangeDict
from .entitlement_aws_license_manager_operations_api import (
    EntitlementAwsLicenseManagerOperationsApi,
    EntitlementAwsLicenseManagerOperationsApiDict,
)
from .enums.status_available import StatusAvailableOrStr
from .issuer import Issuer, IssuerDict
from .metadata import Metadata, MetadataDict


class CreateLicenseVersionRequest(SdkBaseModel):
    license_arn: str = Field(alias="LicenseArn")
    """Amazon Resource Name (ARN) of the license."""

    license_name: str = Field(alias="LicenseName")
    """License name."""

    product_name: str = Field(alias="ProductName")
    """Product name."""

    issuer: Issuer = Field(alias="Issuer")
    home_region: str = Field(alias="HomeRegion")
    """Home Region of the license."""

    validity: DatetimeRange = Field(alias="Validity")
    license_metadata: Optional[list[Metadata]] = Field(default=UNSET, alias="LicenseMetadata")
    """Information about the license."""

    entitlements: list[EntitlementAwsLicenseManagerOperationsApi] = Field(alias="Entitlements")
    """License entitlements."""

    consumption_configuration: ConsumptionConfiguration = Field(alias="ConsumptionConfiguration")
    status: StatusAvailableOrStr = Field(alias="Status")
    """License status."""

    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    source_version: Optional[str] = Field(default=UNSET, alias="SourceVersion")
    """Current version of the license."""

    reset_usage: Optional[bool] = Field(default=UNSET, alias="ResetUsage")
    """Specifies whether to reset the license usage for the new license version. If you don't specify a value, the
    license usage is not reset."""


class CreateLicenseVersionRequestDict(TypedDict):
    license_arn: str
    license_name: str
    product_name: str
    issuer: IssuerDict
    home_region: str
    validity: DatetimeRangeDict
    license_metadata: NotRequired[list[MetadataDict]]
    entitlements: list[EntitlementAwsLicenseManagerOperationsApiDict]
    consumption_configuration: ConsumptionConfigurationDict
    status: StatusAvailableOrStr
    client_token: str
    source_version: NotRequired[str]
    reset_usage: NotRequired[bool]
