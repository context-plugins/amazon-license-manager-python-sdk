from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseManagerUserSubscriptionsFilter(SdkBaseModel):
    attribute: Optional[str] = Field(default=UNSET, alias="Attribute")
    """The name of an attribute to use as a filter."""

    operation: Optional[str] = Field(default=UNSET, alias="Operation")
    """The type of search (For example, eq, geq, leq)"""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """Value of the filter."""


class LicenseManagerUserSubscriptionsFilterDict(TypedDict):
    attribute: NotRequired[str]
    operation: NotRequired[str]
    value: NotRequired[str]
