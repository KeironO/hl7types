"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: PEX_P07.ASSOCIATED_RX_ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PRT import PRT
from ..segments.RXE import RXE
from ..segments.RXR import RXR

from .PEX_P07_NK1_TIMING_QTY import PEX_P07_NK1_TIMING_QTY

_PEX_P07_NK1_TIMING_QTY = PEX_P07_NK1_TIMING_QTY
_PRT = PRT
_RXE = RXE
_RXR = RXR


class PEX_P07_ASSOCIATED_RX_ORDER(HL7Group):
    """HL7 v2 PEX_P07.ASSOCIATED_RX_ORDER group.

    Attributes:
        RXE (RXE): Pharmacy/Treatment Encoded Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        NK1_TIMING_QTY (List[PEX_P07_NK1_TIMING_QTY]): required
        RXR (Optional[List[RXR]]): Pharmacy/Treatment Route, optional
    """

    group_name = 'PEX_P07.ASSOCIATED_RX_ORDER'
    version = '2.8.1'
    declared_members = (
        Member('RXE', _RXE, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('NK1_TIMING_QTY', _PEX_P07_NK1_TIMING_QTY, 3, 1, None, 'group'),
        Member('RXR', _RXR, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXE', _RXE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('NK1_TIMING_QTY', _PEX_P07_NK1_TIMING_QTY, 3, 1, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('RXR', _RXR, 4, 0, None, 'segment')),
        )),
    )

    RXE: _RXE = Field(
        title="RXE",
        description="Pharmacy/Treatment Encoded Order",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    NK1_TIMING_QTY: List[_PEX_P07_NK1_TIMING_QTY] = Field(
        min_length=1,
        title="NK1_TIMING_QTY",
    )

    RXR: Optional[List[_RXR]] = Field(
        default=None,
        title="RXR",
        description="Pharmacy/Treatment Route",
    )

    model_config = ConfigDict(populate_by_name=True)
