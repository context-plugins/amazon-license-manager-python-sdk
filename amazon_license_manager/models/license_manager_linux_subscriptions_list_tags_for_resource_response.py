from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseManagerLinuxSubscriptionsListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET
    """The metadata tags for the requested resource."""


class LicenseManagerLinuxSubscriptionsListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[dict[str, str]]
