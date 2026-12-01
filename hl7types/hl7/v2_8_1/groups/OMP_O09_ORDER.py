"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OMP_O09.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BLG import BLG
from ..segments.CDO import CDO
from ..segments.FT1 import FT1
from ..segments.NTE import NTE
from ..segments.ORC import ORC
from ..segments.PRT import PRT
from ..segments.RXO import RXO
from ..segments.RXR import RXR

from .OMP_O09_COMPONENT import OMP_O09_COMPONENT
from .OMP_O09_OBSERVATION import OMP_O09_OBSERVATION
from .OMP_O09_TIMING import OMP_O09_TIMING

_BLG = BLG
_CDO = CDO
_FT1 = FT1
_NTE = NTE
_OMP_O09_COMPONENT = OMP_O09_COMPONENT
_OMP_O09_OBSERVATION = OMP_O09_OBSERVATION
_OMP_O09_TIMING = OMP_O09_TIMING
_ORC = ORC
_PRT = PRT
_RXO = RXO
_RXR = RXR


class OMP_O09_ORDER(HL7Group):
    """HL7 v2 OMP_O09.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        TIMING (Optional[List[OMP_O09_TIMING]]): optional
        RXO (RXO): Pharmacy/Treatment Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        COMPONENT (Optional[List[OMP_O09_COMPONENT]]): optional
        CDO (Optional[List[CDO]]): Cumulative Dosage, optional
        OBSERVATION (Optional[List[OMP_O09_OBSERVATION]]): optional
        FT1 (Optional[List[FT1]]): Financial Transaction, optional
        BLG (Optional[BLG]): Billing, optional
    """

    group_name = 'OMP_O09.ORDER'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('TIMING', _OMP_O09_TIMING, 2, 0, None, 'group'),
        Member('RXO', _RXO, 3, 1, 1, 'segment'),
        Member('PRT', _PRT, 4, 0, None, 'segment'),
        Member('NTE', _NTE, 5, 0, None, 'segment'),
        Member('RXR', _RXR, 6, 1, None, 'segment'),
        Member('COMPONENT', _OMP_O09_COMPONENT, 7, 0, None, 'group'),
        Member('CDO', _CDO, 8, 0, None, 'segment'),
        Member('OBSERVATION', _OMP_O09_OBSERVATION, 9, 0, None, 'group'),
        Member('FT1', _FT1, 10, 0, None, 'segment'),
        Member('BLG', _BLG, 11, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('TIMING', _OMP_O09_TIMING, 2, 0, None, 'group')),
            Particle('member', (1, 3), 1, 1, member=Member('RXO', _RXO, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('PRT', _PRT, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('NTE', _NTE, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 1, None, member=Member('RXR', _RXR, 6, 1, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('COMPONENT', _OMP_O09_COMPONENT, 7, 0, None, 'group')),
            Particle('member', (1, 8), 0, None, member=Member('CDO', _CDO, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('OBSERVATION', _OMP_O09_OBSERVATION, 9, 0, None, 'group')),
            Particle('member', (1, 10), 0, None, member=Member('FT1', _FT1, 10, 0, None, 'segment')),
            Particle('member', (1, 11), 0, 1, member=Member('BLG', _BLG, 11, 0, 1, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    TIMING: Optional[List[_OMP_O09_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    RXO: _RXO = Field(
        title="RXO",
        description="Pharmacy/Treatment Order",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    RXR: List[_RXR] = Field(
        min_length=1,
        title="RXR",
        description="Pharmacy/Treatment Route",
    )

    COMPONENT: Optional[List[_OMP_O09_COMPONENT]] = Field(
        default=None,
        title="COMPONENT",
    )

    CDO: Optional[List[_CDO]] = Field(
        default=None,
        title="CDO",
        description="Cumulative Dosage",
    )

    OBSERVATION: Optional[List[_OMP_O09_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    FT1: Optional[List[_FT1]] = Field(
        default=None,
        title="FT1",
        description="Financial Transaction",
    )

    BLG: Optional[_BLG] = Field(
        default=None,
        title="BLG",
        description="Billing",
    )

    model_config = ConfigDict(populate_by_name=True)
