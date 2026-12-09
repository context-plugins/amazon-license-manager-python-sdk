from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .product_information_filter import ProductInformationFilter, ProductInformationFilterDict


class ProductInformation(SdkBaseModel):
    resource_type: str = Field(alias="ResourceType")
    """Resource type. The possible values are SSM_MANAGED | RDS."""

    product_information_filter_list: list[ProductInformationFilter] = Field(alias="ProductInformationFilterList")
    """A Product information filter consists of a ProductInformationFilterComparator which is a logical operator, a
    ProductInformationFilterName which specifies the type of filter being declared, and a ProductInformationFilterValue
    that specifies the value to filter on. Accepted values for ProductInformationFilterName are listed here along with
    descriptions and valid options for ProductInformationFilterComparator. The following filters and are supported when
    the resource type is SSM_MANAGED: Application Name - The name of the application. Logical operator is EQUALS.
    Application Publisher - The publis"""


class ProductInformationDict(TypedDict):
    resource_type: str
    product_information_filter_list: list[ProductInformationFilterDict]
