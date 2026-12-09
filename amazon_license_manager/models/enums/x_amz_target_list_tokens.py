from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTokens(str, Enum):
    AWS_LICENSE_MANAGER_LIST_TOKENS = "AWSLicenseManager.ListTokens"

    __str__ = str.__str__


XAmzTargetListTokensOrStr: TypeAlias = Annotated[XAmzTargetListTokens | str, open_enum_validator(XAmzTargetListTokens)]
