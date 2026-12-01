"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: CCI_I22.ROLE_CLINICAL_HISTORY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.VAR import VAR

from .CCI_I22_ROLE_CLINICAL_HISTORY_OBJECT import CCI_I22_ROLE_CLINICAL_HISTORY_OBJECT

_CCI_I22_ROLE_CLINICAL_HISTORY_OBJECT = CCI_I22_ROLE_CLINICAL_HISTORY_OBJECT
_VAR = VAR


class CCI_I22_ROLE_CLINICAL_HISTORY(HL7Group):
    """HL7 v2 CCI_I22.ROLE_CLINICAL_HISTORY group.

    Attributes:
        ROLE_CLINICAL_HISTORY_OBJECT (CCI_I22_ROLE_CLINICAL_HISTORY_OBJECT): required
        VAR (Optional[List[VAR]]): Variance, optional
    """

    group_name = 'CCI_I22.ROLE_CLINICAL_HISTORY'
    version = '2.8.2'
    declared_members = (
        Member('ROLE_CLINICAL_HISTORY_OBJECT', _CCI_I22_ROLE_CLINICAL_HISTORY_OBJECT, 1, 1, 1, 'group'),
        Member('VAR', _VAR, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ROLE_CLINICAL_HISTORY_OBJECT', _CCI_I22_ROLE_CLINICAL_HISTORY_OBJECT, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('VAR', _VAR, 2, 0, None, 'segment')),
        )),
    )

    ROLE_CLINICAL_HISTORY_OBJECT: _CCI_I22_ROLE_CLINICAL_HISTORY_OBJECT = Field(
        title="ROLE_CLINICAL_HISTORY_OBJECT",
    )

    VAR: Optional[List[_VAR]] = Field(
        default=None,
        title="VAR",
        description="Variance",
    )

    model_config = ConfigDict(populate_by_name=True)
