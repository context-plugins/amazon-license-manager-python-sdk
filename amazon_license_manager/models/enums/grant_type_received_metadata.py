from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GrantTypeReceivedMetadata(str, Enum):
    """The type of the grant through which the license was received. Valid values: BuyerGrant - Grants you the
    entitlement to use the license. DelegateGrant - Gives you read-only visibility into the licenses and grants
    distributed to buyers, with no entitlement to use them."""

    BUYER_GRANT = "BuyerGrant"
    DELEGATE_GRANT = "DelegateGrant"

    __str__ = str.__str__


GrantTypeReceivedMetadataOrStr: TypeAlias = Annotated[
    GrantTypeReceivedMetadata | str, open_enum_validator(GrantTypeReceivedMetadata)
]
