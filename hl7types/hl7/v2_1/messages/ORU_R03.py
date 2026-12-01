"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.1
Class: ORU_R03
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.MSH import MSH

from ..groups.ORU_R03_PATIENT_RESULT import ORU_R03_PATIENT_RESULT

_DSC = DSC
_MSH = MSH
_ORU_R03_PATIENT_RESULT = ORU_R03_PATIENT_RESULT


class ORU_R03(HL7Message):
    """HL7 v2 ORU_R03 message.

    Attributes:
        MSH (MSH): MESSAGE HEADER, required
        PATIENT_RESULT (List[ORU_R03_PATIENT_RESULT]): required
        DSC (Optional[DSC]): CONTINUATION POINTER, optional
    """

    structure_id = 'ORU_R03'
    version = '2.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('PATIENT_RESULT', _ORU_R03_PATIENT_RESULT, 2, 1, None, 'group'),
        Member('DSC', _DSC, 3, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('PATIENT_RESULT', _ORU_R03_PATIENT_RESULT, 2, 1, None, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('DSC', _DSC, 3, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MESSAGE HEADER",
    )

    PATIENT_RESULT: List[_ORU_R03_PATIENT_RESULT] = Field(
        min_length=1,
        title="PATIENT_RESULT",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="CONTINUATION POINTER",
    )

    model_config = ConfigDict(populate_by_name=True)
