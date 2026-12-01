"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: OPU_R25
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.NTE import NTE
from ..segments.OBX import OBX
from ..segments.PV1 import PV1
from ..segments.PV2 import PV2
from ..segments.ROL import ROL
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.OPU_R25_ACCESSION_DETAIL import OPU_R25_ACCESSION_DETAIL

_MSH = MSH
_NTE = NTE
_OBX = OBX
_OPU_R25_ACCESSION_DETAIL = OPU_R25_ACCESSION_DETAIL
_PV1 = PV1
_PV2 = PV2
_ROL = ROL
_SFT = SFT
_UAC = UAC


class OPU_R25(HL7Message):
    """OPU - Unsolicited Population/Location-Based Laboratory Observation Message (S7.3.10).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        PV1 (PV1): Patient Visit, required
        PV2 (Optional[PV2]): Patient Visit - Additional Information, optional
        OBX (Optional[List[OBX]]): Observation/Result, optional
        ROL (List[ROL]): Role, required
        ACCESSION_DETAIL (List[OPU_R25_ACCESSION_DETAIL]): required
    """

    structure_id = 'OPU_R25'
    version = '2.6'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
        Member('PV1', _PV1, 5, 1, 1, 'segment'),
        Member('PV2', _PV2, 6, 0, 1, 'segment'),
        Member('OBX', _OBX, 7, 0, None, 'segment'),
        Member('ROL', _ROL, 8, 1, None, 'segment'),
        Member('ACCESSION_DETAIL', _OPU_R25_ACCESSION_DETAIL, 9, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('NTE', _NTE, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('PV1', _PV1, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('PV2', _PV2, 6, 0, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('OBX', _OBX, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('NTE', _NTE, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 1, None, member=Member('ROL', _ROL, 9, 1, None, 'segment')),
            Particle('member', (1, 10), 1, None, member=Member('ACCESSION_DETAIL', _OPU_R25_ACCESSION_DETAIL, 10, 1, None, 'group')),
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

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    PV1: _PV1 = Field(
        title="PV1",
        description="Patient Visit",
    )

    PV2: Optional[_PV2] = Field(
        default=None,
        title="PV2",
        description="Patient Visit - Additional Information",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    ROL: List[_ROL] = Field(
        min_length=1,
        title="ROL",
        description="Role",
    )

    ACCESSION_DETAIL: List[_OPU_R25_ACCESSION_DETAIL] = Field(
        min_length=1,
        title="ACCESSION_DETAIL",
    )

    model_config = ConfigDict(populate_by_name=True)
