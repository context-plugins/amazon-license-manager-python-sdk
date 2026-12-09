from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class RejectGrantResponse(SdkBaseModel):
    grant_arn: Optional[str] = Field(default=UNSET, alias="GrantArn")
    """Grant ARN."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """Grant status."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """Grant version."""


class RejectGrantResponseDict(TypedDict):
    grant_arn: NotRequired[str]
    status: NotRequired[StatusOrStr]
    version: NotRequired[str]
