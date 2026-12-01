"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CCR_I16.CLINICAL_HISTORY_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .CCR_I16_CLINICAL_HISTORY_OBJECT import CCR_I16_CLINICAL_HISTORY_OBJECT
from .CCR_I16_CLINICAL_HISTORY_OBSERVATION import CCR_I16_CLINICAL_HISTORY_OBSERVATION

_CCR_I16_CLINICAL_HISTORY_OBJECT = CCR_I16_CLINICAL_HISTORY_OBJECT
_CCR_I16_CLINICAL_HISTORY_OBSERVATION = CCR_I16_CLINICAL_HISTORY_OBSERVATION


class CCR_I16_CLINICAL_HISTORY_DETAIL(HL7Group):
    """HL7 v2 CCR_I16.CLINICAL_HISTORY_DETAIL group.

    Attributes:
        CLINICAL_HISTORY_OBJECT (CCR_I16_CLINICAL_HISTORY_OBJECT): required
        CLINICAL_HISTORY_OBSERVATION (Optional[List[CCR_I16_CLINICAL_HISTORY_OBSERVATION]]): optional
    """

    group_name = 'CCR_I16.CLINICAL_HISTORY_DETAIL'
    version = '2.8.1'
    declared_members = (
        Member('CLINICAL_HISTORY_OBJECT', _CCR_I16_CLINICAL_HISTORY_OBJECT, 1, 1, 1, 'group'),
        Member('CLINICAL_HISTORY_OBSERVATION', _CCR_I16_CLINICAL_HISTORY_OBSERVATION, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('CLINICAL_HISTORY_OBJECT', _CCR_I16_CLINICAL_HISTORY_OBJECT, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('CLINICAL_HISTORY_OBSERVATION', _CCR_I16_CLINICAL_HISTORY_OBSERVATION, 2, 0, None, 'group')),
        )),
    )

    CLINICAL_HISTORY_OBJECT: _CCR_I16_CLINICAL_HISTORY_OBJECT = Field(
        title="CLINICAL_HISTORY_OBJECT",
    )

    CLINICAL_HISTORY_OBSERVATION: Optional[List[_CCR_I16_CLINICAL_HISTORY_OBSERVATION]] = Field(
        default=None,
        title="CLINICAL_HISTORY_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
