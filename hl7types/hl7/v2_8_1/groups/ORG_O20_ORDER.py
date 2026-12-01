"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: ORG_O20.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTI import CTI
from ..segments.NTE import NTE
from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .ORG_O20_OBSERVATION_GROUP import ORG_O20_OBSERVATION_GROUP
from .ORG_O20_SPECIMEN import ORG_O20_SPECIMEN
from .ORG_O20_TIMING import ORG_O20_TIMING

_CTI = CTI
_NTE = NTE
_ORC = ORC
_ORG_O20_OBSERVATION_GROUP = ORG_O20_OBSERVATION_GROUP
_ORG_O20_SPECIMEN = ORG_O20_SPECIMEN
_ORG_O20_TIMING = ORG_O20_TIMING
_PRT = PRT


class ORG_O20_ORDER(HL7Group):
    """HL7 v2 ORG_O20.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[ORG_O20_TIMING]]): optional
        OBSERVATION_GROUP (Optional[ORG_O20_OBSERVATION_GROUP]): optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
        SPECIMEN (Optional[List[ORG_O20_SPECIMEN]]): optional
    """

    group_name = 'ORG_O20.ORDER'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _ORG_O20_TIMING, 3, 0, None, 'group'),
        Member('OBSERVATION_GROUP', _ORG_O20_OBSERVATION_GROUP, 4, 0, 1, 'group'),
        Member('NTE', _NTE, 5, 0, None, 'segment'),
        Member('CTI', _CTI, 6, 0, None, 'segment'),
        Member('SPECIMEN', _ORG_O20_SPECIMEN, 7, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _ORG_O20_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('OBSERVATION_GROUP', _ORG_O20_OBSERVATION_GROUP, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('NTE', _NTE, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('CTI', _CTI, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('SPECIMEN', _ORG_O20_SPECIMEN, 7, 0, None, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    TIMING: Optional[List[_ORG_O20_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    OBSERVATION_GROUP: Optional[_ORG_O20_OBSERVATION_GROUP] = Field(
        default=None,
        title="OBSERVATION_GROUP",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    SPECIMEN: Optional[List[_ORG_O20_SPECIMEN]] = Field(
        default=None,
        title="SPECIMEN",
    )

    model_config = ConfigDict(populate_by_name=True)
