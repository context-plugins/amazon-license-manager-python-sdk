from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerEndpoint(SdkBaseModel):
    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    """The network address of the endpoint."""


class ServerEndpointDict(TypedDict):
    endpoint: NotRequired[str]
