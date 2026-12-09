from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entitlement_data import EntitlementData, EntitlementDataDict
from .enums.checkout_type import CheckoutTypeOrStr


class CheckoutLicenseRequest(SdkBaseModel):
    product_sku: str = Field(alias="ProductSKU")
    """Product SKU."""

    checkout_type: CheckoutTypeOrStr = Field(alias="CheckoutType")
    """Checkout type."""

    key_fingerprint: str = Field(alias="KeyFingerprint")
    """Key fingerprint identifying the license."""

    entitlements: list[EntitlementData] = Field(alias="Entitlements")
    """License entitlements."""

    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    beneficiary: Optional[str] = Field(default=UNSET, alias="Beneficiary")
    """License beneficiary."""

    node_id: Optional[str] = Field(default=UNSET, alias="NodeId")
    """Node ID."""


class CheckoutLicenseRequestDict(TypedDict):
    product_sku: str
    checkout_type: CheckoutTypeOrStr
    key_fingerprint: str
    entitlements: list[EntitlementDataDict]
    client_token: str
    beneficiary: NotRequired[str]
    node_id: NotRequired[str]
