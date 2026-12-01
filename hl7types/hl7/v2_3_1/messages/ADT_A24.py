"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: ADT_A24
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DB1 import DB1
from ..segments.EVN import EVN
from ..segments.MSH import MSH
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.PV1 import PV1

_DB1 = DB1
_EVN = EVN
_MSH = MSH
_PD1 = PD1
_PID = PID
_PV1 = PV1


class ADT_A24(HL7Message):
    """ADT/ACK -  Link patient information.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        EVN (EVN): EVN - event type segment, required
        PID (PID): PID - patient identification segment, required
        PD1 (Optional[PD1]): PD1 - patient additional demographic segment, optional
        PV1 (Optional[PV1]): PV1 - patient visit segment-, optional
        DB1 (Optional[List[DB1]]): DB1 - Disability segment, optional
    """

    structure_id = 'ADT_A24'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('EVN', _EVN, 2, 1, 1, 'segment'),
        Member('PID', _PID, 3, 1, 1, 'segment'),
        Member('PD1', _PD1, 4, 0, 1, 'segment'),
        Member('PV1', _PV1, 5, 0, 1, 'segment'),
        Member('DB1', _DB1, 6, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('EVN', _EVN, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('PID', _PID, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('PD1', _PD1, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('PV1', _PV1, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('DB1', _DB1, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 1, 1, member=Member('PID', _PID, 7, 1, 1, 'segment')),
            Particle('member', (1, 8), 0, 1, member=Member('PD1', _PD1, 8, 0, 1, 'segment')),
            Particle('member', (1, 9), 0, 1, member=Member('PV1', _PV1, 9, 0, 1, 'segment')),
            Particle('member', (1, 10), 0, None, member=Member('DB1', _DB1, 10, 0, None, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    EVN: _EVN = Field(
        title="EVN",
        description="EVN - event type segment",
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    PD1: Optional[_PD1] = Field(
        default=None,
        title="PD1",
        description="PD1 - patient additional demographic segment",
    )

    PV1: Optional[_PV1] = Field(
        default=None,
        title="PV1",
        description="PV1 - patient visit segment-",
    )

    DB1: Optional[List[_DB1]] = Field(
        default=None,
        title="DB1",
        description="DB1 - Disability segment",
    )

    model_config = ConfigDict(populate_by_name=True)
