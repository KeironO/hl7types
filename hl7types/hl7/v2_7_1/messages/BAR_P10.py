"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: BAR_P10
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DG1 import DG1
from ..segments.EVN import EVN
from ..segments.GP1 import GP1
from ..segments.MSH import MSH
from ..segments.PID import PID
from ..segments.PV1 import PV1
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.BAR_P10_PROCEDURE import BAR_P10_PROCEDURE

_BAR_P10_PROCEDURE = BAR_P10_PROCEDURE
_DG1 = DG1
_EVN = EVN
_GP1 = GP1
_MSH = MSH
_PID = PID
_PV1 = PV1
_SFT = SFT
_UAC = UAC


class BAR_P10(HL7Message):
    """BAR/ACK -Transmit Ambulatory Payment  Classification(APC) (S6.4.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        EVN (EVN): Event Type, required
        PID (PID): Patient Identification, required
        PV1 (PV1): Patient Visit, required
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        GP1 (GP1): Grouping/Reimbursement - Visit, required
        PROCEDURE (Optional[List[BAR_P10_PROCEDURE]]): optional
    """

    structure_id = 'BAR_P10'
    version = '2.7.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('EVN', _EVN, 4, 1, 1, 'segment'),
        Member('PID', _PID, 5, 1, 1, 'segment'),
        Member('PV1', _PV1, 6, 1, 1, 'segment'),
        Member('DG1', _DG1, 7, 0, None, 'segment'),
        Member('GP1', _GP1, 8, 1, 1, 'segment'),
        Member('PROCEDURE', _BAR_P10_PROCEDURE, 9, 0, None, 'group'),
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
            Particle('member', (1, 8), 1, 1, member=Member('GP1', _GP1, 8, 1, 1, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('PROCEDURE', _BAR_P10_PROCEDURE, 9, 0, None, 'group')),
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

    GP1: _GP1 = Field(
        title="GP1",
        description="Grouping/Reimbursement - Visit",
    )

    PROCEDURE: Optional[List[_BAR_P10_PROCEDURE]] = Field(
        default=None,
        title="PROCEDURE",
    )

    model_config = ConfigDict(populate_by_name=True)
