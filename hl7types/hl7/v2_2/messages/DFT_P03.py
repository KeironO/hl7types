"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: DFT_P03
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.EVN import EVN
from ..segments.FT1 import FT1
from ..segments.MSH import MSH
from ..segments.OBX import OBX
from ..segments.PID import PID
from ..segments.PV1 import PV1
from ..segments.PV2 import PV2

_EVN = EVN
_FT1 = FT1
_MSH = MSH
_OBX = OBX
_PID = PID
_PV1 = PV1
_PV2 = PV2


class DFT_P03(HL7Message):
    """HL7 v2 DFT_P03 message.

    Attributes:
        MSH (MSH): MESSAGE HEADER, required
        EVN (EVN): EVENT TYPE, required
        PID (PID): PATIENT IDENTIFICATION, required
        PV1 (Optional[PV1]): PATIENT VISIT, optional
        PV2 (Optional[PV2]): PATIENT VISIT - additional information, optional
        OBX (Optional[List[OBX]]): OBSERVATION RESULT, optional
        FT1 (List[FT1]): FINANCIAL TRANSACTION, required
    """

    structure_id = 'DFT_P03'
    version = '2.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('EVN', _EVN, 2, 1, 1, 'segment'),
        Member('PID', _PID, 3, 1, 1, 'segment'),
        Member('PV1', _PV1, 4, 0, 1, 'segment'),
        Member('PV2', _PV2, 5, 0, 1, 'segment'),
        Member('OBX', _OBX, 6, 0, None, 'segment'),
        Member('FT1', _FT1, 7, 1, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('EVN', _EVN, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('PID', _PID, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('PV1', _PV1, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('PV2', _PV2, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('OBX', _OBX, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 1, None, member=Member('FT1', _FT1, 7, 1, None, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MESSAGE HEADER",
    )

    EVN: _EVN = Field(
        title="EVN",
        description="EVENT TYPE",
    )

    PID: _PID = Field(
        title="PID",
        description="PATIENT IDENTIFICATION",
    )

    PV1: Optional[_PV1] = Field(
        default=None,
        title="PV1",
        description="PATIENT VISIT",
    )

    PV2: Optional[_PV2] = Field(
        default=None,
        title="PV2",
        description="PATIENT VISIT - additional information",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="OBSERVATION RESULT",
    )

    FT1: List[_FT1] = Field(
        min_length=1,
        title="FT1",
        description="FINANCIAL TRANSACTION",
    )

    model_config = ConfigDict(populate_by_name=True)
