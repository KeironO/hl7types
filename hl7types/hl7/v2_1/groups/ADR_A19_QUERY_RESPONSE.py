"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.1
Class: ADR_A19.QUERY_RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.EVN import EVN
from ..segments.PID import PID
from ..segments.PV1 import PV1

_EVN = EVN
_PID = PID
_PV1 = PV1


class ADR_A19_QUERY_RESPONSE(HL7Group):
    """HL7 v2 ADR_A19.QUERY_RESPONSE group.

    Attributes:
        EVN (Optional[EVN]): EVENT TYPE, optional
        PID (PID): PATIENT IDENTIFICATION, required
        PV1 (PV1): PATIENT VISIT, required
    """

    group_name = 'ADR_A19.QUERY_RESPONSE'
    version = '2.1'
    declared_members = (
        Member('EVN', _EVN, 1, 0, 1, 'segment'),
        Member('PID', _PID, 2, 1, 1, 'segment'),
        Member('PV1', _PV1, 3, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('EVN', _EVN, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('PID', _PID, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('PV1', _PV1, 3, 1, 1, 'segment')),
        )),
    )

    EVN: Optional[_EVN] = Field(
        default=None,
        title="EVN",
        description="EVENT TYPE",
    )

    PID: _PID = Field(
        title="PID",
        description="PATIENT IDENTIFICATION",
    )

    PV1: _PV1 = Field(
        title="PV1",
        description="PATIENT VISIT",
    )

    model_config = ConfigDict(populate_by_name=True)
