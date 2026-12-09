from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllowedOperation(str, Enum):
    CREATE_GRANT = "CreateGrant"
    CHECKOUT_LICENSE = "CheckoutLicense"
    CHECKOUT_BORROW_LICENSE = "CheckoutBorrowLicense"
    CHECK_IN_LICENSE = "CheckInLicense"
    EXTEND_CONSUMPTION_LICENSE = "ExtendConsumptionLicense"
    LIST_PURCHASED_LICENSES = "ListPurchasedLicenses"
    CREATE_TOKEN = "CreateToken"
    LIST_RECEIVED_LICENSES = "ListReceivedLicenses"

    __str__ = str.__str__


AllowedOperationOrStr: TypeAlias = Annotated[AllowedOperation | str, open_enum_validator(AllowedOperation)]
