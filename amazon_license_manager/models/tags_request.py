from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str]
    """The metadata tags to assign to the Amazon Web Services resource. Tags are formatted as key value pairs."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
