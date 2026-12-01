"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: DOC_T12.RESULT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.EVN import EVN
from ..segments.OBX import OBX
from ..segments.PID import PID
from ..segments.PV1 import PV1
from ..segments.TXA import TXA

_EVN = EVN
_OBX = OBX
_PID = PID
_PV1 = PV1
_TXA = TXA


class DOC_T12_RESULT(HL7Group):
    """HL7 v2 DOC_T12.RESULT group.

    Attributes:
        EVN (Optional[EVN]): Event type, optional
        PID (PID): Patient Identification, required
        PV1 (PV1): Patient visit, required
        TXA (TXA): Document notification segment, required
        OBX (Optional[List[OBX]]): Observation segment, optional
    """

    group_name = 'DOC_T12.RESULT'
    version = '2.3'
    declared_members = (
        Member('EVN', _EVN, 1, 0, 1, 'segment'),
        Member('PID', _PID, 2, 1, 1, 'segment'),
        Member('PV1', _PV1, 3, 1, 1, 'segment'),
        Member('TXA', _TXA, 4, 1, 1, 'segment'),
        Member('OBX', _OBX, 5, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('EVN', _EVN, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('PID', _PID, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('PV1', _PV1, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('TXA', _TXA, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('OBX', _OBX, 5, 0, None, 'segment')),
        )),
    )

    EVN: Optional[_EVN] = Field(
        default=None,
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

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation segment",
    )

    model_config = ConfigDict(populate_by_name=True)
