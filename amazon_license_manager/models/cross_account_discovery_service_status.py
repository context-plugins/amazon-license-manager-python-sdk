from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CrossAccountDiscoveryServiceStatus(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Status message for cross-account discovery service."""


class CrossAccountDiscoveryServiceStatusDict(TypedDict):
    message: NotRequired[str]
