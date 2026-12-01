"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: ADT_A03
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DB1 import DB1
from ..segments.DG1 import DG1
from ..segments.DRG import DRG
from ..segments.EVN import EVN
from ..segments.MSH import MSH
from ..segments.OBX import OBX
from ..segments.PD1 import PD1
from ..segments.PDA import PDA
from ..segments.PID import PID
from ..segments.PV1 import PV1
from ..segments.PV2 import PV2
from ..segments.ROL import ROL

from ..groups.ADT_A03_PROCEDURE import ADT_A03_PROCEDURE

_ADT_A03_PROCEDURE = ADT_A03_PROCEDURE
_DB1 = DB1
_DG1 = DG1
_DRG = DRG
_EVN = EVN
_MSH = MSH
_OBX = OBX
_PD1 = PD1
_PDA = PDA
_PID = PID
_PV1 = PV1
_PV2 = PV2
_ROL = ROL


class ADT_A03(HL7Message):
    """ADT/ACK -  Discharge/end visit (S3).

    Attributes:
        MSH (MSH): Message Header, required
        EVN (EVN): Event Type, required
        PID (PID): Patient identification, required
        PD1 (Optional[PD1]): patient additional demographic, optional
        ROL (Optional[List[ROL]]): Role, optional
        PV1 (PV1): Patient visit, required
        PV2 (Optional[PV2]): Patient visit - additional information, optional
        DB1 (Optional[List[DB1]]): Disability, optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        DRG (Optional[DRG]): Diagnosis Related Group, optional
        PROCEDURE (Optional[List[ADT_A03_PROCEDURE]]): optional
        OBX (Optional[List[OBX]]): Observation/Result, optional
        PDA (Optional[PDA]): Patient death and autopsy, optional
    """

    structure_id = 'ADT_A03'
    version = '2.4'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('EVN', _EVN, 2, 1, 1, 'segment'),
        Member('PID', _PID, 3, 1, 1, 'segment'),
        Member('PD1', _PD1, 4, 0, 1, 'segment'),
        Member('ROL', _ROL, 5, 0, None, 'segment'),
        Member('PV1', _PV1, 6, 1, 1, 'segment'),
        Member('PV2', _PV2, 7, 0, 1, 'segment'),
        Member('DB1', _DB1, 8, 0, None, 'segment'),
        Member('DG1', _DG1, 9, 0, None, 'segment'),
        Member('DRG', _DRG, 10, 0, 1, 'segment'),
        Member('PROCEDURE', _ADT_A03_PROCEDURE, 11, 0, None, 'group'),
        Member('OBX', _OBX, 12, 0, None, 'segment'),
        Member('PDA', _PDA, 13, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('EVN', _EVN, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('PID', _PID, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('PD1', _PD1, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('ROL', _ROL, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('PV1', _PV1, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('PV2', _PV2, 7, 0, 1, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('ROL', _ROL, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('DB1', _DB1, 9, 0, None, 'segment')),
            Particle('member', (1, 10), 0, None, member=Member('DG1', _DG1, 10, 0, None, 'segment')),
            Particle('member', (1, 11), 0, 1, member=Member('DRG', _DRG, 11, 0, 1, 'segment')),
            Particle('member', (1, 12), 0, None, member=Member('PROCEDURE', _ADT_A03_PROCEDURE, 12, 0, None, 'group')),
            Particle('member', (1, 13), 0, None, member=Member('OBX', _OBX, 13, 0, None, 'segment')),
            Particle('member', (1, 14), 0, 1, member=Member('PDA', _PDA, 14, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    EVN: _EVN = Field(
        title="EVN",
        description="Event Type",
    )

    PID: _PID = Field(
        title="PID",
        description="Patient identification",
    )

    PD1: Optional[_PD1] = Field(
        default=None,
        title="PD1",
        description="patient additional demographic",
    )

    ROL: Optional[List[_ROL]] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    PV1: _PV1 = Field(
        title="PV1",
        description="Patient visit",
    )

    PV2: Optional[_PV2] = Field(
        default=None,
        title="PV2",
        description="Patient visit - additional information",
    )

    DB1: Optional[List[_DB1]] = Field(
        default=None,
        title="DB1",
        description="Disability",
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

    PROCEDURE: Optional[List[_ADT_A03_PROCEDURE]] = Field(
        default=None,
        title="PROCEDURE",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    PDA: Optional[_PDA] = Field(
        default=None,
        title="PDA",
        description="Patient death and autopsy",
    )

    model_config = ConfigDict(populate_by_name=True)
