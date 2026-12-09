from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseManagerUserSubscriptionsListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags for the specified resource."""


class LicenseManagerUserSubscriptionsListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[dict[str, str]]
