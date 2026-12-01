"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: PEX_P07.PEX_CAUSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PCR import PCR
from ..segments.PRB import PRB

from .PEX_P07_ASSOCIATED_PERSON import PEX_P07_ASSOCIATED_PERSON
from .PEX_P07_OBSERVATION import PEX_P07_OBSERVATION
from .PEX_P07_RX_ADMINISTRATION import PEX_P07_RX_ADMINISTRATION
from .PEX_P07_RX_ORDER import PEX_P07_RX_ORDER
from .PEX_P07_STUDY import PEX_P07_STUDY

_NTE = NTE
_PCR = PCR
_PEX_P07_ASSOCIATED_PERSON = PEX_P07_ASSOCIATED_PERSON
_PEX_P07_OBSERVATION = PEX_P07_OBSERVATION
_PEX_P07_RX_ADMINISTRATION = PEX_P07_RX_ADMINISTRATION
_PEX_P07_RX_ORDER = PEX_P07_RX_ORDER
_PEX_P07_STUDY = PEX_P07_STUDY
_PRB = PRB


class PEX_P07_PEX_CAUSE(HL7Group):
    """HL7 v2 PEX_P07.PEX_CAUSE group.

    Attributes:
        PCR (PCR): Possible Causal Relationship, required
        RX_ORDER (Optional[PEX_P07_RX_ORDER]): optional
        RX_ADMINISTRATION (Optional[List[PEX_P07_RX_ADMINISTRATION]]): optional
        PRB (Optional[List[PRB]]): Problem Details, optional
        OBSERVATION (Optional[List[PEX_P07_OBSERVATION]]): optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        ASSOCIATED_PERSON (Optional[PEX_P07_ASSOCIATED_PERSON]): optional
        STUDY (Optional[List[PEX_P07_STUDY]]): optional
    """

    group_name = 'PEX_P07.PEX_CAUSE'
    version = '2.8.2'
    declared_members = (
        Member('PCR', _PCR, 1, 1, 1, 'segment'),
        Member('RX_ORDER', _PEX_P07_RX_ORDER, 2, 0, 1, 'group'),
        Member('RX_ADMINISTRATION', _PEX_P07_RX_ADMINISTRATION, 3, 0, None, 'group'),
        Member('PRB', _PRB, 4, 0, None, 'segment'),
        Member('OBSERVATION', _PEX_P07_OBSERVATION, 5, 0, None, 'group'),
        Member('NTE', _NTE, 6, 0, None, 'segment'),
        Member('ASSOCIATED_PERSON', _PEX_P07_ASSOCIATED_PERSON, 7, 0, 1, 'group'),
        Member('STUDY', _PEX_P07_STUDY, 8, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PCR', _PCR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('RX_ORDER', _PEX_P07_RX_ORDER, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('RX_ADMINISTRATION', _PEX_P07_RX_ADMINISTRATION, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('PRB', _PRB, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('OBSERVATION', _PEX_P07_OBSERVATION, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('NTE', _NTE, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('ASSOCIATED_PERSON', _PEX_P07_ASSOCIATED_PERSON, 7, 0, 1, 'group')),
            Particle('member', (1, 8), 0, None, member=Member('STUDY', _PEX_P07_STUDY, 8, 0, None, 'group')),
        )),
    )

    PCR: _PCR = Field(
        title="PCR",
        description="Possible Causal Relationship",
    )

    RX_ORDER: Optional[_PEX_P07_RX_ORDER] = Field(
        default=None,
        title="RX_ORDER",
    )

    RX_ADMINISTRATION: Optional[List[_PEX_P07_RX_ADMINISTRATION]] = Field(
        default=None,
        title="RX_ADMINISTRATION",
    )

    PRB: Optional[List[_PRB]] = Field(
        default=None,
        title="PRB",
        description="Problem Details",
    )

    OBSERVATION: Optional[List[_PEX_P07_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    ASSOCIATED_PERSON: Optional[_PEX_P07_ASSOCIATED_PERSON] = Field(
        default=None,
        title="ASSOCIATED_PERSON",
    )

    STUDY: Optional[List[_PEX_P07_STUDY]] = Field(
        default=None,
        title="STUDY",
    )

    model_config = ConfigDict(populate_by_name=True)
