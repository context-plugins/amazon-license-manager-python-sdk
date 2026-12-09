from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .product_user_summary import ProductUserSummary, ProductUserSummaryDict


class ListProductSubscriptionsResponse(SdkBaseModel):
    product_user_summaries: Optional[list[ProductUserSummary]] = Field(default=UNSET, alias="ProductUserSummaries")
    """Metadata that describes the list product subscriptions operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListProductSubscriptionsResponseDict(TypedDict):
    product_user_summaries: NotRequired[list[ProductUserSummaryDict]]
    next_token: NotRequired[str]
