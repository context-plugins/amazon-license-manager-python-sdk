from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CheckoutType(str, Enum):
    """Checkout type."""

    PROVISIONAL = "PROVISIONAL"
    PERPETUAL = "PERPETUAL"

    __str__ = str.__str__


CheckoutTypeOrStr: TypeAlias = Annotated[CheckoutType | str, open_enum_validator(CheckoutType)]
