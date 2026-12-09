from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_rule_statement import InstanceRuleStatement, InstanceRuleStatementDict
from .license_configuration_rule_statement import (
    LicenseConfigurationRuleStatement,
    LicenseConfigurationRuleStatementDict,
)
from .license_rule_statement import LicenseRuleStatement, LicenseRuleStatementDict


class RuleStatement(SdkBaseModel):
    license_configuration_rule_statement: Optional[LicenseConfigurationRuleStatement] = Field(
        default=UNSET, alias="LicenseConfigurationRuleStatement"
    )
    license_rule_statement: Optional[LicenseRuleStatement] = Field(default=UNSET, alias="LicenseRuleStatement")
    instance_rule_statement: Optional[InstanceRuleStatement] = Field(default=UNSET, alias="InstanceRuleStatement")


class RuleStatementDict(TypedDict):
    license_configuration_rule_statement: NotRequired[LicenseConfigurationRuleStatementDict]
    license_rule_statement: NotRequired[LicenseRuleStatementDict]
    instance_rule_statement: NotRequired[InstanceRuleStatementDict]
