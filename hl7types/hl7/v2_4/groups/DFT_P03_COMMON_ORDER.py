"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: DFT_P03.COMMON_ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC

from .DFT_P03_OBSERVATION import DFT_P03_OBSERVATION
from .DFT_P03_ORDER import DFT_P03_ORDER

_DFT_P03_OBSERVATION = DFT_P03_OBSERVATION
_DFT_P03_ORDER = DFT_P03_ORDER
_ORC = ORC


class DFT_P03_COMMON_ORDER(HL7Group):
    """HL7 v2 DFT_P03.COMMON_ORDER group.

    Attributes:
        ORC (Optional[ORC]): Common Order, optional
        ORDER (Optional[DFT_P03_ORDER]): optional
        OBSERVATION (Optional[List[DFT_P03_OBSERVATION]]): optional
    """

    group_name = 'DFT_P03.COMMON_ORDER'
    version = '2.4'
    declared_members = (
        Member('ORC', _ORC, 1, 0, 1, 'segment'),
        Member('ORDER', _DFT_P03_ORDER, 2, 0, 1, 'group'),
        Member('OBSERVATION', _DFT_P03_OBSERVATION, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('ORC', _ORC, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ORDER', _DFT_P03_ORDER, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('OBSERVATION', _DFT_P03_OBSERVATION, 3, 0, None, 'group')),
        )),
    )

    ORC: Optional[_ORC] = Field(
        default=None,
        title="ORC",
        description="Common Order",
    )

    ORDER: Optional[_DFT_P03_ORDER] = Field(
        default=None,
        title="ORDER",
    )

    OBSERVATION: Optional[List[_DFT_P03_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
