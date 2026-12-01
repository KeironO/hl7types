"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.1
Class: ADT_A14
Type: Message
"""
from __future__ import annotations

from typing import Optional, Any
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DG1 import DG1
from ..segments.EVN import EVN
from ..segments.MSH import MSH
from ..segments.NK1 import NK1
from ..segments.PID import PID
from ..segments.PV1 import PV1

_DG1 = DG1
_EVN = EVN
_MSH = MSH
_NK1 = NK1
_PID = PID
_PV1 = PV1


class ADT_A14(HL7Message):
    """HL7 v2 ADT_A14 message.

    Attributes:
        MSH (MSH): MESSAGE HEADER, required
        EVN (EVN): EVENT TYPE, required
        PID (PID): PATIENT IDENTIFICATION, required
        pd1 (Any): PATIENT DEMOGRAPHICS, required
        NK1 (NK1): NEXT OF KIN, required
        PV1 (PV1): PATIENT VISIT, required
        DG1 (Optional[DG1]): DIAGNOSIS, optional
    """

    structure_id = 'ADT_A14'
    version = '2.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('EVN', _EVN, 2, 1, 1, 'segment'),
        Member('PID', _PID, 3, 1, 1, 'segment'),
        Member('pd1', None, 4, 1, 1, 'unresolved'),
        Member('NK1', _NK1, 5, 1, 1, 'segment'),
        Member('PV1', _PV1, 6, 1, 1, 'segment'),
        Member('DG1', _DG1, 7, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('EVN', _EVN, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('PID', _PID, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('pd1', None, 4, 1, 1, 'unresolved')),
            Particle('member', (1, 5), 1, 1, member=Member('NK1', _NK1, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('PV1', _PV1, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('DG1', _DG1, 7, 0, 1, 'segment')),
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

    pd1: Any

    NK1: _NK1 = Field(
        title="NK1",
        description="NEXT OF KIN",
    )

    PV1: _PV1 = Field(
        title="PV1",
        description="PATIENT VISIT",
    )

    DG1: Optional[_DG1] = Field(
        default=None,
        title="DG1",
        description="DIAGNOSIS",
    )

    model_config = ConfigDict(populate_by_name=True)
