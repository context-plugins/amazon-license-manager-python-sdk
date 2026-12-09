from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .product_user_summary import ProductUserSummary, ProductUserSummaryDict


class StartProductSubscriptionResponse(SdkBaseModel):
    product_user_summary: ProductUserSummary = Field(alias="ProductUserSummary")


class StartProductSubscriptionResponseDict(TypedDict):
    product_user_summary: ProductUserSummaryDict
