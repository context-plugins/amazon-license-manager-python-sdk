from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCheckoutLicense(str, Enum):
    AWS_LICENSE_MANAGER_CHECKOUT_LICENSE = "AWSLicenseManager.CheckoutLicense"

    __str__ = str.__str__


XAmzTargetCheckoutLicenseOrStr: TypeAlias = Annotated[
    XAmzTargetCheckoutLicense | str, open_enum_validator(XAmzTargetCheckoutLicense)
]
