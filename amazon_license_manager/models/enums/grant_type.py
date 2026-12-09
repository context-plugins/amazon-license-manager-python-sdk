from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GrantType(str, Enum):
    """The type of grant to create. For more information about each type, see the preceding description of this
    operation. Valid values: BuyerGrant - The default grant type if you don't specify a value. Conveys the entitlement
    to use the license. DelegateGrant - Gives the grantee read-only visibility into the licenses and grants that you
    have distributed to buyers, with no entitlement to use them."""

    BUYER_GRANT = "BuyerGrant"
    DELEGATE_GRANT = "DelegateGrant"

    __str__ = str.__str__


GrantTypeOrStr: TypeAlias = Annotated[GrantType | str, open_enum_validator(GrantType)]
