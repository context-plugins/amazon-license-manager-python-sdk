from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteGrantRequest(SdkBaseModel):
    grant_arn: str = Field(alias="GrantArn")
    """Amazon Resource Name (ARN) of the grant."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The Status reason for the delete request."""

    version: str = Field(alias="Version")
    """Current version of the grant."""


class DeleteGrantRequestDict(TypedDict):
    grant_arn: str
    status_reason: NotRequired[str]
    version: str
