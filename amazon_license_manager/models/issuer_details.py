from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IssuerDetails(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Issuer name."""

    sign_key: Optional[str] = Field(default=UNSET, alias="SignKey")
    """Asymmetric KMS key from Key Management Service. The KMS key must have a key usage of sign and verify, and support
    the RSASSA-PSS SHA-256 signing algorithm."""

    key_fingerprint: Optional[str] = Field(default=UNSET, alias="KeyFingerprint")
    """Issuer key fingerprint."""


class IssuerDetailsDict(TypedDict):
    name: NotRequired[str]
    sign_key: NotRequired[str]
    key_fingerprint: NotRequired[str]
