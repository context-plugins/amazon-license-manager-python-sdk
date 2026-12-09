from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Metadata(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The key name."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value."""


class MetadataDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
