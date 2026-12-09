from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .and_rule_statement import AndRuleStatement, AndRuleStatementDict
from .matching_rule_statement import MatchingRuleStatement, MatchingRuleStatementDict
from .or_rule_statement import OrRuleStatement, OrRuleStatementDict
from .script_rule_statement import ScriptRuleStatement, ScriptRuleStatementDict


class InstanceRuleStatement(SdkBaseModel):
    and_rule_statement: Optional[AndRuleStatement] = Field(default=UNSET, alias="AndRuleStatement")
    or_rule_statement: Optional[OrRuleStatement] = Field(default=UNSET, alias="OrRuleStatement")
    matching_rule_statement: Optional[MatchingRuleStatement] = Field(default=UNSET, alias="MatchingRuleStatement")
    script_rule_statement: Optional[ScriptRuleStatement] = Field(default=UNSET, alias="ScriptRuleStatement")


class InstanceRuleStatementDict(TypedDict):
    and_rule_statement: NotRequired[AndRuleStatementDict]
    or_rule_statement: NotRequired[OrRuleStatementDict]
    matching_rule_statement: NotRequired[MatchingRuleStatementDict]
    script_rule_statement: NotRequired[ScriptRuleStatementDict]
