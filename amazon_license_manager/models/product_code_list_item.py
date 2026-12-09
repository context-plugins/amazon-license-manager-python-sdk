from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProductCodeListItem(SdkBaseModel):
    product_code_id: str = Field(alias="ProductCodeId")
    """The product code ID"""

    product_code_type: Literal["marketplace"] = Field(default="marketplace", alias="ProductCodeType")
    """The product code type"""


class ProductCodeListItemDict(TypedDict):
    product_code_id: str
    product_code_type: Literal["marketplace"]
