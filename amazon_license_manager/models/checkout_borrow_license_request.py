from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entitlement_data import EntitlementData, EntitlementDataDict
from .metadata import Metadata, MetadataDict


class CheckoutBorrowLicenseRequest(SdkBaseModel):
    license_arn: str = Field(alias="LicenseArn")
    """Amazon Resource Name (ARN) of the license. The license must use the borrow consumption configuration."""

    entitlements: list[EntitlementData] = Field(alias="Entitlements")
    """License entitlements. Partial checkouts are not supported."""

    digital_signature_method: Literal["JWT_PS384"] = Field(default="JWT_PS384", alias="DigitalSignatureMethod")
    """Digital signature method. The possible value is JSON Web Signature (JWS) algorithm PS384. For more information,
    see RFC 7518 Digital Signature with RSASSA-PSS."""

    node_id: Optional[str] = Field(default=UNSET, alias="NodeId")
    """Node ID."""

    checkout_metadata: Optional[list[Metadata]] = Field(default=UNSET, alias="CheckoutMetadata")
    """Information about constraints."""

    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class CheckoutBorrowLicenseRequestDict(TypedDict):
    license_arn: str
    entitlements: list[EntitlementDataDict]
    digital_signature_method: Literal["JWT_PS384"]
    node_id: NotRequired[str]
    checkout_metadata: NotRequired[list[MetadataDict]]
    client_token: str
