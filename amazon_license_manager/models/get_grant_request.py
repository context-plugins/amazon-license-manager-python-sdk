from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetGrantRequest(SdkBaseModel):
    grant_arn: str = Field(alias="GrantArn")
    """Amazon Resource Name (ARN) of the grant."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """Grant version."""


class GetGrantRequestDict(TypedDict):
    grant_arn: str
    version: NotRequired[str]
