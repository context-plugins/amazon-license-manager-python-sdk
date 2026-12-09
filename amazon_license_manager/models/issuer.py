from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Issuer(SdkBaseModel):
    name: str = Field(alias="Name")
    """Issuer name."""

    sign_key: Optional[str] = Field(default=UNSET, alias="SignKey")
    """Asymmetric KMS key from Key Management Service. The KMS key must have a key usage of sign and verify, and support
    the RSASSA-PSS SHA-256 signing algorithm."""


class IssuerDict(TypedDict):
    name: str
    sign_key: NotRequired[str]
