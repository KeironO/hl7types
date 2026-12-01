"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: OUL_R23.CONTAINER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.INV import INV
from ..segments.SAC import SAC

from .OUL_R23_ORDER import OUL_R23_ORDER

_INV = INV
_OUL_R23_ORDER = OUL_R23_ORDER
_SAC = SAC


class OUL_R23_CONTAINER(HL7Group):
    """HL7 v2 OUL_R23.CONTAINER group.

    Attributes:
        SAC (SAC): Specimen Container detail, required
        INV (Optional[INV]): Inventory Detail, optional
        ORDER (List[OUL_R23_ORDER]): required
    """

    group_name = 'OUL_R23.CONTAINER'
    version = '2.5.1'
    declared_members = (
        Member('SAC', _SAC, 1, 1, 1, 'segment'),
        Member('INV', _INV, 2, 0, 1, 'segment'),
        Member('ORDER', _OUL_R23_ORDER, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SAC', _SAC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('INV', _INV, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('ORDER', _OUL_R23_ORDER, 3, 1, None, 'group')),
        )),
    )

    SAC: _SAC = Field(
        title="SAC",
        description="Specimen Container detail",
    )

    INV: Optional[_INV] = Field(
        default=None,
        title="INV",
        description="Inventory Detail",
    )

    ORDER: List[_OUL_R23_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
