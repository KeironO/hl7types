"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: ORU_R30
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.ARV import ARV
from ..segments.MSH import MSH
from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.ORC import ORC
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.PRT import PRT
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.ORU_R30_OBSERVATION import ORU_R30_OBSERVATION
from ..groups.ORU_R30_PATIENT_OBSERVATION import ORU_R30_PATIENT_OBSERVATION
from ..groups.ORU_R30_TIMING_QTY import ORU_R30_TIMING_QTY
from ..groups.ORU_R30_VISIT import ORU_R30_VISIT

_ARV = ARV
_MSH = MSH
_NTE = NTE
_OBR = OBR
_ORC = ORC
_ORU_R30_OBSERVATION = ORU_R30_OBSERVATION
_ORU_R30_PATIENT_OBSERVATION = ORU_R30_PATIENT_OBSERVATION
_ORU_R30_TIMING_QTY = ORU_R30_TIMING_QTY
_ORU_R30_VISIT = ORU_R30_VISIT
_PD1 = PD1
_PID = PID
_PRT = PRT
_SFT = SFT
_UAC = UAC


class ORU_R30(HL7Message):
    """ORU - Unsolicited Point-Of-Care Observation Message Without Existing Order - Pla (S7.3.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        ARV (Optional[List[ARV]]): Access Restriction, optional
        PATIENT_OBSERVATION (Optional[List[ORU_R30_PATIENT_OBSERVATION]]): optional
        VISIT (Optional[ORU_R30_VISIT]): optional
        ORC (ORC): Common Order, required
        OBR (OBR): Observation Request, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        TIMING_QTY (Optional[List[ORU_R30_TIMING_QTY]]): optional
        OBSERVATION (List[ORU_R30_OBSERVATION]): required
    """

    structure_id = 'ORU_R30'
    version = '2.8.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('PID', _PID, 4, 1, 1, 'segment'),
        Member('PD1', _PD1, 5, 0, 1, 'segment'),
        Member('PRT', _PRT, 6, 0, None, 'segment'),
        Member('ARV', _ARV, 7, 0, None, 'segment'),
        Member('PATIENT_OBSERVATION', _ORU_R30_PATIENT_OBSERVATION, 8, 0, None, 'group'),
        Member('VISIT', _ORU_R30_VISIT, 9, 0, 1, 'group'),
        Member('ORC', _ORC, 10, 1, 1, 'segment'),
        Member('OBR', _OBR, 11, 1, 1, 'segment'),
        Member('NTE', _NTE, 12, 0, None, 'segment'),
        Member('TIMING_QTY', _ORU_R30_TIMING_QTY, 13, 0, None, 'group'),
        Member('OBSERVATION', _ORU_R30_OBSERVATION, 14, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('PID', _PID, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('PD1', _PD1, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('PRT', _PRT, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('ARV', _ARV, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('PATIENT_OBSERVATION', _ORU_R30_PATIENT_OBSERVATION, 8, 0, None, 'group')),
            Particle('member', (1, 9), 0, 1, member=Member('VISIT', _ORU_R30_VISIT, 9, 0, 1, 'group')),
            Particle('member', (1, 10), 1, 1, member=Member('ORC', _ORC, 10, 1, 1, 'segment')),
            Particle('member', (1, 11), 0, None, member=Member('PRT', _PRT, 11, 0, None, 'segment')),
            Particle('member', (1, 12), 1, 1, member=Member('OBR', _OBR, 12, 1, 1, 'segment')),
            Particle('member', (1, 13), 0, None, member=Member('NTE', _NTE, 13, 0, None, 'segment')),
            Particle('member', (1, 14), 0, None, member=Member('PRT', _PRT, 14, 0, None, 'segment')),
            Particle('member', (1, 15), 0, None, member=Member('TIMING_QTY', _ORU_R30_TIMING_QTY, 15, 0, None, 'group')),
            Particle('member', (1, 16), 1, None, member=Member('OBSERVATION', _ORU_R30_OBSERVATION, 16, 1, None, 'group')),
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

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    PD1: Optional[_PD1] = Field(
        default=None,
        title="PD1",
        description="Patient Additional Demographic",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    ARV: Optional[List[_ARV]] = Field(
        default=None,
        title="ARV",
        description="Access Restriction",
    )

    PATIENT_OBSERVATION: Optional[List[_ORU_R30_PATIENT_OBSERVATION]] = Field(
        default=None,
        title="PATIENT_OBSERVATION",
    )

    VISIT: Optional[_ORU_R30_VISIT] = Field(
        default=None,
        title="VISIT",
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    TIMING_QTY: Optional[List[_ORU_R30_TIMING_QTY]] = Field(
        default=None,
        title="TIMING_QTY",
    )

    OBSERVATION: List[_ORU_R30_OBSERVATION] = Field(
        min_length=1,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
