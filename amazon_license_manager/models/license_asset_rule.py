from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rule_statement import RuleStatement, RuleStatementDict


class LicenseAssetRule(SdkBaseModel):
    rule_statement: RuleStatement = Field(alias="RuleStatement")


class LicenseAssetRuleDict(TypedDict):
    rule_statement: RuleStatementDict
