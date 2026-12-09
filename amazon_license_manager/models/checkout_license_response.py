from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entitlement_data import EntitlementData, EntitlementDataDict
from .enums.checkout_type import CheckoutTypeOrStr


class CheckoutLicenseResponse(SdkBaseModel):
    checkout_type: Optional[CheckoutTypeOrStr] = Field(default=UNSET, alias="CheckoutType")
    """Checkout type."""

    license_consumption_token: Optional[str] = Field(default=UNSET, alias="LicenseConsumptionToken")
    """License consumption token."""

    entitlements_allowed: Optional[list[EntitlementData]] = Field(default=UNSET, alias="EntitlementsAllowed")
    """Allowed license entitlements."""

    signed_token: Optional[str] = Field(default=UNSET, alias="SignedToken")
    """Signed token."""

    node_id: Optional[str] = Field(default=UNSET, alias="NodeId")
    """Node ID."""

    issued_at: Optional[str] = Field(default=UNSET, alias="IssuedAt")
    """Date and time at which the license checkout is issued."""

    expiration: Optional[str] = Field(default=UNSET, alias="Expiration")
    """Date and time at which the license checkout expires."""

    license_arn: Optional[str] = Field(default=UNSET, alias="LicenseArn")
    """Amazon Resource Name (ARN) of the checkout license."""


class CheckoutLicenseResponseDict(TypedDict):
    checkout_type: NotRequired[CheckoutTypeOrStr]
    license_consumption_token: NotRequired[str]
    entitlements_allowed: NotRequired[list[EntitlementDataDict]]
    signed_token: NotRequired[str]
    node_id: NotRequired[str]
    issued_at: NotRequired[str]
    expiration: NotRequired[str]
    license_arn: NotRequired[str]
