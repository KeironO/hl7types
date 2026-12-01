"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RDE_O11.PHARMACY_TREATMENT_INFUSION_ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PRT import PRT
from ..segments.RXV import RXV

from .RDE_O11_TIMING_ENCODED import RDE_O11_TIMING_ENCODED

_NTE = NTE
_PRT = PRT
_RDE_O11_TIMING_ENCODED = RDE_O11_TIMING_ENCODED
_RXV = RXV


class RDE_O11_PHARMACY_TREATMENT_INFUSION_ORDER(HL7Group):
    """HL7 v2 RDE_O11.PHARMACY_TREATMENT_INFUSION_ORDER group.

    Attributes:
        RXV (RXV): Pharmacy/Treatment Infusion, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        TIMING_ENCODED (List[RDE_O11_TIMING_ENCODED]): required
    """

    group_name = 'RDE_O11.PHARMACY_TREATMENT_INFUSION_ORDER'
    version = '2.8.1'
    declared_members = (
        Member('RXV', _RXV, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('TIMING_ENCODED', _RDE_O11_TIMING_ENCODED, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXV', _RXV, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('TIMING_ENCODED', _RDE_O11_TIMING_ENCODED, 4, 1, None, 'group')),
        )),
    )

    RXV: _RXV = Field(
        title="RXV",
        description="Pharmacy/Treatment Infusion",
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

    TIMING_ENCODED: List[_RDE_O11_TIMING_ENCODED] = Field(
        min_length=1,
        title="TIMING_ENCODED",
    )

    model_config = ConfigDict(populate_by_name=True)
