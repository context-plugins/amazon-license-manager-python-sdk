from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .product_code_list_item import ProductCodeListItem, ProductCodeListItemDict


class LicenseConversionContext(SdkBaseModel):
    usage_operation: Optional[str] = Field(default=UNSET, alias="UsageOperation")
    """The Usage operation value that corresponds to the license type you are converting your resource from. For more
    information about which platforms correspond to which usage operation values see Sample data: usage operation by
    platform"""

    product_codes: Optional[list[ProductCodeListItem]] = Field(default=UNSET, alias="ProductCodes")
    """Product codes referred to in the license conversion process."""


class LicenseConversionContextDict(TypedDict):
    usage_operation: NotRequired[str]
    product_codes: NotRequired[list[ProductCodeListItemDict]]
