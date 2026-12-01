"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CCM_I21.CLINICAL_HISTORY_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .CCM_I21_CLINICAL_HISTORY_OBJECT import CCM_I21_CLINICAL_HISTORY_OBJECT
from .CCM_I21_CLINICAL_HISTORY_OBSERVATION import CCM_I21_CLINICAL_HISTORY_OBSERVATION

_CCM_I21_CLINICAL_HISTORY_OBJECT = CCM_I21_CLINICAL_HISTORY_OBJECT
_CCM_I21_CLINICAL_HISTORY_OBSERVATION = CCM_I21_CLINICAL_HISTORY_OBSERVATION


class CCM_I21_CLINICAL_HISTORY_DETAIL(HL7Group):
    """HL7 v2 CCM_I21.CLINICAL_HISTORY_DETAIL group.

    Attributes:
        CLINICAL_HISTORY_OBJECT (CCM_I21_CLINICAL_HISTORY_OBJECT): required
        CLINICAL_HISTORY_OBSERVATION (Optional[List[CCM_I21_CLINICAL_HISTORY_OBSERVATION]]): optional
    """

    group_name = 'CCM_I21.CLINICAL_HISTORY_DETAIL'
    version = '2.8.1'
    declared_members = (
        Member('CLINICAL_HISTORY_OBJECT', _CCM_I21_CLINICAL_HISTORY_OBJECT, 1, 1, 1, 'group'),
        Member('CLINICAL_HISTORY_OBSERVATION', _CCM_I21_CLINICAL_HISTORY_OBSERVATION, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('CLINICAL_HISTORY_OBJECT', _CCM_I21_CLINICAL_HISTORY_OBJECT, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('CLINICAL_HISTORY_OBSERVATION', _CCM_I21_CLINICAL_HISTORY_OBSERVATION, 2, 0, None, 'group')),
        )),
    )

    CLINICAL_HISTORY_OBJECT: _CCM_I21_CLINICAL_HISTORY_OBJECT = Field(
        title="CLINICAL_HISTORY_OBJECT",
    )

    CLINICAL_HISTORY_OBSERVATION: Optional[List[_CCM_I21_CLINICAL_HISTORY_OBSERVATION]] = Field(
        default=None,
        title="CLINICAL_HISTORY_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
