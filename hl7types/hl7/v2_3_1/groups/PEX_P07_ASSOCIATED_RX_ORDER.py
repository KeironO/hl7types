"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PEX_P07.ASSOCIATED_RX_ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RXE import RXE
from ..segments.RXR import RXR

_RXE = RXE
_RXR = RXR


class PEX_P07_ASSOCIATED_RX_ORDER(HL7Group):
    """HL7 v2 PEX_P07.ASSOCIATED_RX_ORDER group.

    Attributes:
        RXE (RXE): RXE - pharmacy/treatment encoded order segment, required
        RXR (Optional[List[RXR]]): RXR - pharmacy/treatment route segment, optional
    """

    group_name = 'PEX_P07.ASSOCIATED_RX_ORDER'
    version = '2.3.1'
    declared_members = (
        Member('RXE', _RXE, 1, 1, 1, 'segment'),
        Member('RXR', _RXR, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXE', _RXE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('RXR', _RXR, 2, 0, None, 'segment')),
        )),
    )

    RXE: _RXE = Field(
        title="RXE",
        description="RXE - pharmacy/treatment encoded order segment",
    )

    RXR: Optional[List[_RXR]] = Field(
        default=None,
        title="RXR",
        description="RXR - pharmacy/treatment route segment",
    )

    model_config = ConfigDict(populate_by_name=True)
