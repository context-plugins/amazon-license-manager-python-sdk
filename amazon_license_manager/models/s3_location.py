from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Location(SdkBaseModel):
    bucket: Optional[str] = UNSET
    """Name of the S3 bucket reports are published to."""

    key_prefix: Optional[str] = Field(default=UNSET, alias="keyPrefix")
    """Prefix of the S3 bucket reports are published to."""


class S3LocationDict(TypedDict):
    bucket: NotRequired[str]
    key_prefix: NotRequired[str]
