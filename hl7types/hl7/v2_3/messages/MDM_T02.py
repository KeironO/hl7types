"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: MDM_T02
Type: Message
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.EVN import EVN
from ..segments.MSH import MSH
from ..segments.OBX import OBX
from ..segments.PID import PID
from ..segments.PV1 import PV1
from ..segments.TXA import TXA

_EVN = EVN
_MSH = MSH
_OBX = OBX
_PID = PID
_PV1 = PV1
_TXA = TXA


class MDM_T02(HL7Message):
    """MDM/ACK - Original document notification and content.

    Attributes:
        MSH (MSH): Message header segment, required
        EVN (EVN): Event type, required
        PID (PID): Patient Identification, required
        PV1 (PV1): Patient visit, required
        TXA (TXA): Document notification segment, required
        OBX (List[OBX]): Observation segment, required
    """

    structure_id = 'MDM_T02'
    version = '2.3'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('EVN', _EVN, 2, 1, 1, 'segment'),
        Member('PID', _PID, 3, 1, 1, 'segment'),
        Member('PV1', _PV1, 4, 1, 1, 'segment'),
        Member('TXA', _TXA, 5, 1, 1, 'segment'),
        Member('OBX', _OBX, 6, 1, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('EVN', _EVN, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('PID', _PID, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('PV1', _PV1, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('TXA', _TXA, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 1, None, member=Member('OBX', _OBX, 6, 1, None, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message header segment",
    )

    EVN: _EVN = Field(
        title="EVN",
        description="Event type",
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    PV1: _PV1 = Field(
        title="PV1",
        description="Patient visit",
    )

    TXA: _TXA = Field(
        title="TXA",
        description="Document notification segment",
    )

    OBX: List[_OBX] = Field(
        min_length=1,
        title="OBX",
        description="Observation segment",
    )

    model_config = ConfigDict(populate_by_name=True)
