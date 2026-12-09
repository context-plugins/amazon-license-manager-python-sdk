from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProductInformationFilter(SdkBaseModel):
    product_information_filter_name: str = Field(alias="ProductInformationFilterName")
    """Filter name."""

    product_information_filter_value: Optional[list[str]] = Field(default=UNSET, alias="ProductInformationFilterValue")
    """Filter value."""

    product_information_filter_comparator: str = Field(alias="ProductInformationFilterComparator")
    """Logical operator."""


class ProductInformationFilterDict(TypedDict):
    product_information_filter_name: str
    product_information_filter_value: NotRequired[list[str]]
    product_information_filter_comparator: str
