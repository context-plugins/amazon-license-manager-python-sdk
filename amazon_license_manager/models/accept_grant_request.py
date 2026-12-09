from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AcceptGrantRequest(SdkBaseModel):
    grant_arn: str = Field(alias="GrantArn")
    """Amazon Resource Name (ARN) of the grant."""


class AcceptGrantRequestDict(TypedDict):
    grant_arn: str
