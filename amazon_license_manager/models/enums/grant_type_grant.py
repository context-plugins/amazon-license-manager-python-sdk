from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GrantTypeGrant(str, Enum):
    """The type of the grant. Valid values: BuyerGrant - Grants the entitlement to use the license. DelegateGrant -
    Gives the grantee read-only visibility into the licenses and grants distributed to buyers, with no entitlement to
    use them."""

    BUYER_GRANT = "BuyerGrant"
    DELEGATE_GRANT = "DelegateGrant"

    __str__ = str.__str__


GrantTypeGrantOrStr: TypeAlias = Annotated[GrantTypeGrant | str, open_enum_validator(GrantTypeGrant)]
