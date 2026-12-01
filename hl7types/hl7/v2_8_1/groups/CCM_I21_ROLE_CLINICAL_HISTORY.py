"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CCM_I21.ROLE_CLINICAL_HISTORY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.VAR import VAR

from .CCM_I21_ROLE_CLINICAL_HISTORY_OBJECT import CCM_I21_ROLE_CLINICAL_HISTORY_OBJECT

_CCM_I21_ROLE_CLINICAL_HISTORY_OBJECT = CCM_I21_ROLE_CLINICAL_HISTORY_OBJECT
_VAR = VAR


class CCM_I21_ROLE_CLINICAL_HISTORY(HL7Group):
    """HL7 v2 CCM_I21.ROLE_CLINICAL_HISTORY group.

    Attributes:
        ROLE_CLINICAL_HISTORY_OBJECT (CCM_I21_ROLE_CLINICAL_HISTORY_OBJECT): required
        VAR (Optional[List[VAR]]): Variance, optional
    """

    group_name = 'CCM_I21.ROLE_CLINICAL_HISTORY'
    version = '2.8.1'
    declared_members = (
        Member('ROLE_CLINICAL_HISTORY_OBJECT', _CCM_I21_ROLE_CLINICAL_HISTORY_OBJECT, 1, 1, 1, 'group'),
        Member('VAR', _VAR, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ROLE_CLINICAL_HISTORY_OBJECT', _CCM_I21_ROLE_CLINICAL_HISTORY_OBJECT, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('VAR', _VAR, 2, 0, None, 'segment')),
        )),
    )

    ROLE_CLINICAL_HISTORY_OBJECT: _CCM_I21_ROLE_CLINICAL_HISTORY_OBJECT = Field(
        title="ROLE_CLINICAL_HISTORY_OBJECT",
    )

    VAR: Optional[List[_VAR]] = Field(
        default=None,
        title="VAR",
        description="Variance",
    )

    model_config = ConfigDict(populate_by_name=True)
