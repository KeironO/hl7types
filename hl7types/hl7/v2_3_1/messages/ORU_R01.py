"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: ORU_R01
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.MSH import MSH

from ..groups.ORU_R01_PATIENT_RESULT import ORU_R01_PATIENT_RESULT

_DSC = DSC
_MSH = MSH
_ORU_R01_PATIENT_RESULT = ORU_R01_PATIENT_RESULT


class ORU_R01(HL7Message):
    """ORU/ACK - Unsolicited transmission of an observation message.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        PATIENT_RESULT (List[ORU_R01_PATIENT_RESULT]): required
        DSC (Optional[DSC]): DSC - Continuation pointer segment, optional
    """

    structure_id = 'ORU_R01'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('PATIENT_RESULT', _ORU_R01_PATIENT_RESULT, 2, 1, None, 'group'),
        Member('DSC', _DSC, 3, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('PATIENT_RESULT', _ORU_R01_PATIENT_RESULT, 2, 1, None, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('DSC', _DSC, 3, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    PATIENT_RESULT: List[_ORU_R01_PATIENT_RESULT] = Field(
        min_length=1,
        title="PATIENT_RESULT",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="DSC - Continuation pointer segment",
    )

    model_config = ConfigDict(populate_by_name=True)
