from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequestTagResource(SdkBaseModel):
    tags: dict[str, str] = Field(alias="Tags")
    """The tags to apply to the specified resource."""


class TagsRequestTagResourceDict(TypedDict):
    tags: dict[str, str]
