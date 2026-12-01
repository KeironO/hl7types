"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: PEX_P07.ASSOCIATED_PERSON
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NK1 import NK1
from ..segments.PRB import PRB

from .PEX_P07_ASSOCIATED_OBSERVATION import PEX_P07_ASSOCIATED_OBSERVATION
from .PEX_P07_ASSOCIATED_RX_ADMIN import PEX_P07_ASSOCIATED_RX_ADMIN
from .PEX_P07_ASSOCIATED_RX_ORDER import PEX_P07_ASSOCIATED_RX_ORDER

_NK1 = NK1
_PEX_P07_ASSOCIATED_OBSERVATION = PEX_P07_ASSOCIATED_OBSERVATION
_PEX_P07_ASSOCIATED_RX_ADMIN = PEX_P07_ASSOCIATED_RX_ADMIN
_PEX_P07_ASSOCIATED_RX_ORDER = PEX_P07_ASSOCIATED_RX_ORDER
_PRB = PRB


class PEX_P07_ASSOCIATED_PERSON(HL7Group):
    """HL7 v2 PEX_P07.ASSOCIATED_PERSON group.

    Attributes:
        NK1 (NK1): Next of Kin / Associated Parties, required
        ASSOCIATED_RX_ORDER (Optional[PEX_P07_ASSOCIATED_RX_ORDER]): optional
        ASSOCIATED_RX_ADMIN (Optional[List[PEX_P07_ASSOCIATED_RX_ADMIN]]): optional
        PRB (Optional[List[PRB]]): Problem Details, optional
        ASSOCIATED_OBSERVATION (Optional[List[PEX_P07_ASSOCIATED_OBSERVATION]]): optional
    """

    group_name = 'PEX_P07.ASSOCIATED_PERSON'
    version = '2.8.1'
    declared_members = (
        Member('NK1', _NK1, 1, 1, 1, 'segment'),
        Member('ASSOCIATED_RX_ORDER', _PEX_P07_ASSOCIATED_RX_ORDER, 2, 0, 1, 'group'),
        Member('ASSOCIATED_RX_ADMIN', _PEX_P07_ASSOCIATED_RX_ADMIN, 3, 0, None, 'group'),
        Member('PRB', _PRB, 4, 0, None, 'segment'),
        Member('ASSOCIATED_OBSERVATION', _PEX_P07_ASSOCIATED_OBSERVATION, 5, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('NK1', _NK1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ASSOCIATED_RX_ORDER', _PEX_P07_ASSOCIATED_RX_ORDER, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('ASSOCIATED_RX_ADMIN', _PEX_P07_ASSOCIATED_RX_ADMIN, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('PRB', _PRB, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('ASSOCIATED_OBSERVATION', _PEX_P07_ASSOCIATED_OBSERVATION, 5, 0, None, 'group')),
        )),
    )

    NK1: _NK1 = Field(
        title="NK1",
        description="Next of Kin / Associated Parties",
    )

    ASSOCIATED_RX_ORDER: Optional[_PEX_P07_ASSOCIATED_RX_ORDER] = Field(
        default=None,
        title="ASSOCIATED_RX_ORDER",
    )

    ASSOCIATED_RX_ADMIN: Optional[List[_PEX_P07_ASSOCIATED_RX_ADMIN]] = Field(
        default=None,
        title="ASSOCIATED_RX_ADMIN",
    )

    PRB: Optional[List[_PRB]] = Field(
        default=None,
        title="PRB",
        description="Problem Details",
    )

    ASSOCIATED_OBSERVATION: Optional[List[_PEX_P07_ASSOCIATED_OBSERVATION]] = Field(
        default=None,
        title="ASSOCIATED_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
