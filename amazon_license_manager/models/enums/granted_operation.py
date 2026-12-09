from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GrantedOperation(str, Enum):
    CREATE_GRANT = "CreateGrant"
    CHECKOUT_LICENSE = "CheckoutLicense"
    CHECKOUT_BORROW_LICENSE = "CheckoutBorrowLicense"
    CHECK_IN_LICENSE = "CheckInLicense"
    EXTEND_CONSUMPTION_LICENSE = "ExtendConsumptionLicense"
    LIST_PURCHASED_LICENSES = "ListPurchasedLicenses"
    CREATE_TOKEN = "CreateToken"
    LIST_RECEIVED_LICENSES = "ListReceivedLicenses"

    __str__ = str.__str__


GrantedOperationOrStr: TypeAlias = Annotated[GrantedOperation | str, open_enum_validator(GrantedOperation)]
