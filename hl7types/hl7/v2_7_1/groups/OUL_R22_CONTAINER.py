"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: OUL_R22.CONTAINER
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.INV import INV
from ..segments.SAC import SAC

_INV = INV
_SAC = SAC


class OUL_R22_CONTAINER(HL7Group):
    """HL7 v2 OUL_R22.CONTAINER group.

    Attributes:
        SAC (SAC): Specimen Container detail, required
        INV (Optional[INV]): Inventory Detail, optional
    """

    group_name = 'OUL_R22.CONTAINER'
    version = '2.7.1'
    declared_members = (
        Member('SAC', _SAC, 1, 1, 1, 'segment'),
        Member('INV', _INV, 2, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SAC', _SAC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('INV', _INV, 2, 0, 1, 'segment')),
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

    model_config = ConfigDict(populate_by_name=True)
