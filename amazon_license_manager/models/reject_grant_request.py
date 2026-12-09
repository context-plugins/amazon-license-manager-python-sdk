from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RejectGrantRequest(SdkBaseModel):
    grant_arn: str = Field(alias="GrantArn")
    """Amazon Resource Name (ARN) of the grant."""


class RejectGrantRequestDict(TypedDict):
    grant_arn: str
