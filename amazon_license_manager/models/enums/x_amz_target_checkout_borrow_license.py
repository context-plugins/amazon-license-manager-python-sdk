from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCheckoutBorrowLicense(str, Enum):
    AWS_LICENSE_MANAGER_CHECKOUT_BORROW_LICENSE = "AWSLicenseManager.CheckoutBorrowLicense"

    __str__ = str.__str__


XAmzTargetCheckoutBorrowLicenseOrStr: TypeAlias = Annotated[
    XAmzTargetCheckoutBorrowLicense | str, open_enum_validator(XAmzTargetCheckoutBorrowLicense)
]
