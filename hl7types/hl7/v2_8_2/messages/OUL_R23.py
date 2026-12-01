"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OUL_R23
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.MSH import MSH
from ..segments.NK1 import NK1
from ..segments.NTE import NTE
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.OUL_R23_PATIENT import OUL_R23_PATIENT
from ..groups.OUL_R23_SPECIMEN import OUL_R23_SPECIMEN

_DSC = DSC
_MSH = MSH
_NK1 = NK1
_NTE = NTE
_OUL_R23_PATIENT = OUL_R23_PATIENT
_OUL_R23_SPECIMEN = OUL_R23_SPECIMEN
_SFT = SFT
_UAC = UAC


class OUL_R23(HL7Message):
    """OUL - Unsolicited Specimen Container Oriented Observation Message (S7.3.10).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        NTE (Optional[NTE]): Notes and Comments, optional
        PATIENT (Optional[OUL_R23_PATIENT]): optional
        NK1 (Optional[List[NK1]]): Next of Kin / Associated Parties, optional
        SPECIMEN (List[OUL_R23_SPECIMEN]): required
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'OUL_R23'
    version = '2.8.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('NTE', _NTE, 4, 0, 1, 'segment'),
        Member('PATIENT', _OUL_R23_PATIENT, 5, 0, 1, 'group'),
        Member('NK1', _NK1, 6, 0, None, 'segment'),
        Member('SPECIMEN', _OUL_R23_SPECIMEN, 7, 1, None, 'group'),
        Member('DSC', _DSC, 8, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('NTE', _NTE, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('PATIENT', _OUL_R23_PATIENT, 5, 0, 1, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('NK1', _NK1, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 1, None, member=Member('SPECIMEN', _OUL_R23_SPECIMEN, 7, 1, None, 'group')),
            Particle('member', (1, 8), 0, 1, member=Member('DSC', _DSC, 8, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    SFT: Optional[List[_SFT]] = Field(
        default=None,
        title="SFT",
        description="Software Segment",
    )

    UAC: Optional[_UAC] = Field(
        default=None,
        title="UAC",
        description="User Authentication Credential Segment",
    )

    NTE: Optional[_NTE] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    PATIENT: Optional[_OUL_R23_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="Next of Kin / Associated Parties",
    )

    SPECIMEN: List[_OUL_R23_SPECIMEN] = Field(
        min_length=1,
        title="SPECIMEN",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
