"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: BAR_P12
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DG1 import DG1
from ..segments.DRG import DRG
from ..segments.EVN import EVN
from ..segments.MSH import MSH
from ..segments.OBX import OBX
from ..segments.PID import PID
from ..segments.PV1 import PV1
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.BAR_P12_PROCEDURE import BAR_P12_PROCEDURE

_BAR_P12_PROCEDURE = BAR_P12_PROCEDURE
_DG1 = DG1
_DRG = DRG
_EVN = EVN
_MSH = MSH
_OBX = OBX
_PID = PID
_PV1 = PV1
_SFT = SFT
_UAC = UAC


class BAR_P12(HL7Message):
    """BAR/ACK - Update Diagnosis/Procedure (S6.4.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        EVN (EVN): Event Type, required
        PID (PID): Patient Identification, required
        PV1 (PV1): Patient Visit, required
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        DRG (Optional[DRG]): Diagnosis Related Group, optional
        PROCEDURE (Optional[List[BAR_P12_PROCEDURE]]): optional
        OBX (Optional[OBX]): Observation/Result, optional
    """

    structure_id = 'BAR_P12'
    version = '2.8.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('EVN', _EVN, 4, 1, 1, 'segment'),
        Member('PID', _PID, 5, 1, 1, 'segment'),
        Member('PV1', _PV1, 6, 1, 1, 'segment'),
        Member('DG1', _DG1, 7, 0, None, 'segment'),
        Member('DRG', _DRG, 8, 0, 1, 'segment'),
        Member('PROCEDURE', _BAR_P12_PROCEDURE, 9, 0, None, 'group'),
        Member('OBX', _OBX, 10, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('EVN', _EVN, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('PID', _PID, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('PV1', _PV1, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('DG1', _DG1, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, 1, member=Member('DRG', _DRG, 8, 0, 1, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('PROCEDURE', _BAR_P12_PROCEDURE, 9, 0, None, 'group')),
            Particle('member', (1, 10), 0, 1, member=Member('OBX', _OBX, 10, 0, 1, 'segment')),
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

    EVN: _EVN = Field(
        title="EVN",
        description="Event Type",
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    PV1: _PV1 = Field(
        title="PV1",
        description="Patient Visit",
    )

    DG1: Optional[List[_DG1]] = Field(
        default=None,
        title="DG1",
        description="Diagnosis",
    )

    DRG: Optional[_DRG] = Field(
        default=None,
        title="DRG",
        description="Diagnosis Related Group",
    )

    PROCEDURE: Optional[List[_BAR_P12_PROCEDURE]] = Field(
        default=None,
        title="PROCEDURE",
    )

    OBX: Optional[_OBX] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    model_config = ConfigDict(populate_by_name=True)
