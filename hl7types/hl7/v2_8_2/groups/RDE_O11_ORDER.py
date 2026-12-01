"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: RDE_O11.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BLG import BLG
from ..segments.CDO import CDO
from ..segments.CTI import CTI
from ..segments.FT1 import FT1
from ..segments.NTE import NTE
from ..segments.ORC import ORC
from ..segments.PRT import PRT
from ..segments.RXC import RXC
from ..segments.RXE import RXE
from ..segments.RXR import RXR

from .RDE_O11_OBSERVATION import RDE_O11_OBSERVATION
from .RDE_O11_ORDER_DETAIL import RDE_O11_ORDER_DETAIL
from .RDE_O11_PHARMACY_TREATMENT_INFUSION_ORDER import RDE_O11_PHARMACY_TREATMENT_INFUSION_ORDER
from .RDE_O11_TIMING import RDE_O11_TIMING
from .RDE_O11_TIMING_ENCODED import RDE_O11_TIMING_ENCODED

_BLG = BLG
_CDO = CDO
_CTI = CTI
_FT1 = FT1
_NTE = NTE
_ORC = ORC
_PRT = PRT
_RDE_O11_OBSERVATION = RDE_O11_OBSERVATION
_RDE_O11_ORDER_DETAIL = RDE_O11_ORDER_DETAIL
_RDE_O11_PHARMACY_TREATMENT_INFUSION_ORDER = RDE_O11_PHARMACY_TREATMENT_INFUSION_ORDER
_RDE_O11_TIMING = RDE_O11_TIMING
_RDE_O11_TIMING_ENCODED = RDE_O11_TIMING_ENCODED
_RXC = RXC
_RXE = RXE
_RXR = RXR


class RDE_O11_ORDER(HL7Group):
    """HL7 v2 RDE_O11.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[RDE_O11_TIMING]]): optional
        ORDER_DETAIL (Optional[RDE_O11_ORDER_DETAIL]): optional
        RXE (RXE): Pharmacy/Treatment Encoded Order, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        TIMING_ENCODED (List[RDE_O11_TIMING_ENCODED]): required
        PHARMACY_TREATMENT_INFUSION_ORDER (Optional[List[RDE_O11_PHARMACY_TREATMENT_INFUSION_ORDER]]): optional
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        RXC (Optional[List[RXC]]): Pharmacy/Treatment Component Order, optional
        CDO (Optional[List[CDO]]): Cumulative Dosage, optional
        OBSERVATION (Optional[List[RDE_O11_OBSERVATION]]): optional
        FT1 (Optional[List[FT1]]): Financial Transaction, optional
        BLG (Optional[BLG]): Billing, optional
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
    """

    group_name = 'RDE_O11.ORDER'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _RDE_O11_TIMING, 3, 0, None, 'group'),
        Member('ORDER_DETAIL', _RDE_O11_ORDER_DETAIL, 4, 0, 1, 'group'),
        Member('RXE', _RXE, 5, 1, 1, 'segment'),
        Member('NTE', _NTE, 6, 0, None, 'segment'),
        Member('TIMING_ENCODED', _RDE_O11_TIMING_ENCODED, 7, 1, None, 'group'),
        Member('PHARMACY_TREATMENT_INFUSION_ORDER', _RDE_O11_PHARMACY_TREATMENT_INFUSION_ORDER, 8, 0, None, 'group'),
        Member('RXR', _RXR, 9, 1, None, 'segment'),
        Member('RXC', _RXC, 10, 0, None, 'segment'),
        Member('CDO', _CDO, 11, 0, None, 'segment'),
        Member('OBSERVATION', _RDE_O11_OBSERVATION, 12, 0, None, 'group'),
        Member('FT1', _FT1, 13, 0, None, 'segment'),
        Member('BLG', _BLG, 14, 0, 1, 'segment'),
        Member('CTI', _CTI, 15, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _RDE_O11_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('ORDER_DETAIL', _RDE_O11_ORDER_DETAIL, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 1, 1, member=Member('RXE', _RXE, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('PRT', _PRT, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('NTE', _NTE, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 1, None, member=Member('TIMING_ENCODED', _RDE_O11_TIMING_ENCODED, 8, 1, None, 'group')),
            Particle('member', (1, 9), 0, None, member=Member('PHARMACY_TREATMENT_INFUSION_ORDER', _RDE_O11_PHARMACY_TREATMENT_INFUSION_ORDER, 9, 0, None, 'group')),
            Particle('member', (1, 10), 1, None, member=Member('RXR', _RXR, 10, 1, None, 'segment')),
            Particle('member', (1, 11), 0, None, member=Member('RXC', _RXC, 11, 0, None, 'segment')),
            Particle('member', (1, 12), 0, None, member=Member('CDO', _CDO, 12, 0, None, 'segment')),
            Particle('member', (1, 13), 0, None, member=Member('OBSERVATION', _RDE_O11_OBSERVATION, 13, 0, None, 'group')),
            Particle('member', (1, 14), 0, None, member=Member('FT1', _FT1, 14, 0, None, 'segment')),
            Particle('member', (1, 15), 0, 1, member=Member('BLG', _BLG, 15, 0, 1, 'segment')),
            Particle('member', (1, 16), 0, None, member=Member('CTI', _CTI, 16, 0, None, 'segment')),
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

    TIMING: Optional[List[_RDE_O11_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    ORDER_DETAIL: Optional[_RDE_O11_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    RXE: _RXE = Field(
        title="RXE",
        description="Pharmacy/Treatment Encoded Order",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    TIMING_ENCODED: List[_RDE_O11_TIMING_ENCODED] = Field(
        min_length=1,
        title="TIMING_ENCODED",
    )

    PHARMACY_TREATMENT_INFUSION_ORDER: Optional[List[_RDE_O11_PHARMACY_TREATMENT_INFUSION_ORDER]] = Field(
        default=None,
        title="PHARMACY_TREATMENT_INFUSION_ORDER",
    )

    RXR: List[_RXR] = Field(
        min_length=1,
        title="RXR",
        description="Pharmacy/Treatment Route",
    )

    RXC: Optional[List[_RXC]] = Field(
        default=None,
        title="RXC",
        description="Pharmacy/Treatment Component Order",
    )

    CDO: Optional[List[_CDO]] = Field(
        default=None,
        title="CDO",
        description="Cumulative Dosage",
    )

    OBSERVATION: Optional[List[_RDE_O11_OBSERVATION]] = Field(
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

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    model_config = ConfigDict(populate_by_name=True)
