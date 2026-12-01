"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OMG_O19.ORDER_PRIOR
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTD import CTD
from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .OMG_O19_OBSERVATION_PRIOR import OMG_O19_OBSERVATION_PRIOR
from .OMG_O19_TIMING_PRIOR import OMG_O19_TIMING_PRIOR

_CTD = CTD
_NTE = NTE
_OBR = OBR
_OMG_O19_OBSERVATION_PRIOR = OMG_O19_OBSERVATION_PRIOR
_OMG_O19_TIMING_PRIOR = OMG_O19_TIMING_PRIOR
_ORC = ORC
_PRT = PRT


class OMG_O19_ORDER_PRIOR(HL7Group):
    """HL7 v2 OMG_O19.ORDER_PRIOR group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        OBR (OBR): Observation Request, required
        TIMING_PRIOR (Optional[List[OMG_O19_TIMING_PRIOR]]): optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        CTD (Optional[CTD]): Contact Data, optional
        OBSERVATION_PRIOR (List[OMG_O19_OBSERVATION_PRIOR]): required
    """

    group_name = 'OMG_O19.ORDER_PRIOR'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('OBR', _OBR, 3, 1, 1, 'segment'),
        Member('TIMING_PRIOR', _OMG_O19_TIMING_PRIOR, 4, 0, None, 'group'),
        Member('NTE', _NTE, 5, 0, None, 'segment'),
        Member('CTD', _CTD, 6, 0, 1, 'segment'),
        Member('OBSERVATION_PRIOR', _OMG_O19_OBSERVATION_PRIOR, 7, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('OBR', _OBR, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('TIMING_PRIOR', _OMG_O19_TIMING_PRIOR, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('NTE', _NTE, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('PRT', _PRT, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('CTD', _CTD, 7, 0, 1, 'segment')),
            Particle('member', (1, 8), 1, None, member=Member('OBSERVATION_PRIOR', _OMG_O19_OBSERVATION_PRIOR, 8, 1, None, 'group')),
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

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    TIMING_PRIOR: Optional[List[_OMG_O19_TIMING_PRIOR]] = Field(
        default=None,
        title="TIMING_PRIOR",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    CTD: Optional[_CTD] = Field(
        default=None,
        title="CTD",
        description="Contact Data",
    )

    OBSERVATION_PRIOR: List[_OMG_O19_OBSERVATION_PRIOR] = Field(
        min_length=1,
        title="OBSERVATION_PRIOR",
    )

    model_config = ConfigDict(populate_by_name=True)
