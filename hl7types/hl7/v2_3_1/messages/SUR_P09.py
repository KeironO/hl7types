"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: SUR_P09
Type: Message
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH

from ..groups.SUR_P09_FACILITY import SUR_P09_FACILITY

_MSH = MSH
_SUR_P09_FACILITY = SUR_P09_FACILITY


class SUR_P09(HL7Message):
    """SUR - Summary product experience report.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        FACILITY (List[SUR_P09_FACILITY]): required
    """

    structure_id = 'SUR_P09'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('FACILITY', _SUR_P09_FACILITY, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('FACILITY', _SUR_P09_FACILITY, 2, 1, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    FACILITY: List[_SUR_P09_FACILITY] = Field(
        min_length=1,
        title="FACILITY",
    )

    model_config = ConfigDict(populate_by_name=True)
