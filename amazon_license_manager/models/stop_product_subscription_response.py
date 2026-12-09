from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .product_user_summary import ProductUserSummary, ProductUserSummaryDict


class StopProductSubscriptionResponse(SdkBaseModel):
    product_user_summary: ProductUserSummary = Field(alias="ProductUserSummary")


class StopProductSubscriptionResponseDict(TypedDict):
    product_user_summary: ProductUserSummaryDict
