"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: CCI_I22.CLINICAL_HISTORY_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .CCI_I22_CLINICAL_HISTORY_OBJECT import CCI_I22_CLINICAL_HISTORY_OBJECT
from .CCI_I22_CLINICAL_HISTORY_OBSERVATION import CCI_I22_CLINICAL_HISTORY_OBSERVATION

_CCI_I22_CLINICAL_HISTORY_OBJECT = CCI_I22_CLINICAL_HISTORY_OBJECT
_CCI_I22_CLINICAL_HISTORY_OBSERVATION = CCI_I22_CLINICAL_HISTORY_OBSERVATION


class CCI_I22_CLINICAL_HISTORY_DETAIL(HL7Group):
    """HL7 v2 CCI_I22.CLINICAL_HISTORY_DETAIL group.

    Attributes:
        CLINICAL_HISTORY_OBJECT (CCI_I22_CLINICAL_HISTORY_OBJECT): required
        CLINICAL_HISTORY_OBSERVATION (Optional[List[CCI_I22_CLINICAL_HISTORY_OBSERVATION]]): optional
    """

    group_name = 'CCI_I22.CLINICAL_HISTORY_DETAIL'
    version = '2.8.2'
    declared_members = (
        Member('CLINICAL_HISTORY_OBJECT', _CCI_I22_CLINICAL_HISTORY_OBJECT, 1, 1, 1, 'group'),
        Member('CLINICAL_HISTORY_OBSERVATION', _CCI_I22_CLINICAL_HISTORY_OBSERVATION, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('CLINICAL_HISTORY_OBJECT', _CCI_I22_CLINICAL_HISTORY_OBJECT, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('CLINICAL_HISTORY_OBSERVATION', _CCI_I22_CLINICAL_HISTORY_OBSERVATION, 2, 0, None, 'group')),
        )),
    )

    CLINICAL_HISTORY_OBJECT: _CCI_I22_CLINICAL_HISTORY_OBJECT = Field(
        title="CLINICAL_HISTORY_OBJECT",
    )

    CLINICAL_HISTORY_OBSERVATION: Optional[List[_CCI_I22_CLINICAL_HISTORY_OBSERVATION]] = Field(
        default=None,
        title="CLINICAL_HISTORY_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
