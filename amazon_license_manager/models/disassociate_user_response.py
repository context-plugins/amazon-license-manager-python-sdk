from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .instance_user_summary import InstanceUserSummary, InstanceUserSummaryDict


class DisassociateUserResponse(SdkBaseModel):
    instance_user_summary: InstanceUserSummary = Field(alias="InstanceUserSummary")


class DisassociateUserResponseDict(TypedDict):
    instance_user_summary: InstanceUserSummaryDict
