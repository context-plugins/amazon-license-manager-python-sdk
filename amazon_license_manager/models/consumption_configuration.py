from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .borrow_configuration import BorrowConfiguration, BorrowConfigurationDict
from .enums.renew_type import RenewTypeOrStr
from .provisional_configuration import ProvisionalConfiguration, ProvisionalConfigurationDict


class ConsumptionConfiguration(SdkBaseModel):
    renew_type: Optional[RenewTypeOrStr] = Field(default=UNSET, alias="RenewType")
    """Renewal frequency."""

    provisional_configuration: Optional[ProvisionalConfiguration] = Field(
        default=UNSET, alias="ProvisionalConfiguration"
    )
    borrow_configuration: Optional[BorrowConfiguration] = Field(default=UNSET, alias="BorrowConfiguration")


class ConsumptionConfigurationDict(TypedDict):
    renew_type: NotRequired[RenewTypeOrStr]
    provisional_configuration: NotRequired[ProvisionalConfigurationDict]
    borrow_configuration: NotRequired[BorrowConfigurationDict]
