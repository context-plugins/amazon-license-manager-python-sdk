from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entitlement_data import EntitlementData, EntitlementDataDict
from .metadata import Metadata, MetadataDict


class CheckoutBorrowLicenseResponse(SdkBaseModel):
    license_arn: Optional[str] = Field(default=UNSET, alias="LicenseArn")
    """Amazon Resource Name (ARN) of the license."""

    license_consumption_token: Optional[str] = Field(default=UNSET, alias="LicenseConsumptionToken")
    """License consumption token."""

    entitlements_allowed: Optional[list[EntitlementData]] = Field(default=UNSET, alias="EntitlementsAllowed")
    """Allowed license entitlements."""

    node_id: Optional[str] = Field(default=UNSET, alias="NodeId")
    """Node ID."""

    signed_token: Optional[str] = Field(default=UNSET, alias="SignedToken")
    """Signed token."""

    issued_at: Optional[str] = Field(default=UNSET, alias="IssuedAt")
    """Date and time at which the license checkout is issued."""

    expiration: Optional[str] = Field(default=UNSET, alias="Expiration")
    """Date and time at which the license checkout expires."""

    checkout_metadata: Optional[list[Metadata]] = Field(default=UNSET, alias="CheckoutMetadata")
    """Information about constraints."""


class CheckoutBorrowLicenseResponseDict(TypedDict):
    license_arn: NotRequired[str]
    license_consumption_token: NotRequired[str]
    entitlements_allowed: NotRequired[list[EntitlementDataDict]]
    node_id: NotRequired[str]
    signed_token: NotRequired[str]
    issued_at: NotRequired[str]
    expiration: NotRequired[str]
    checkout_metadata: NotRequired[list[MetadataDict]]
