"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: ORD_O04.TIMING_DIET
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.TQ1 import TQ1
from ..segments.TQ2 import TQ2

_TQ1 = TQ1
_TQ2 = TQ2


class ORD_O04_TIMING_DIET(HL7Group):
    """HL7 v2 ORD_O04.TIMING_DIET group.

    Attributes:
        TQ1 (TQ1): Timing/Quantity, required
        TQ2 (Optional[List[TQ2]]): Timing/Quantity Relationship, optional
    """

    group_name = 'ORD_O04.TIMING_DIET'
    version = '2.8.2'
    declared_members = (
        Member('TQ1', _TQ1, 1, 1, 1, 'segment'),
        Member('TQ2', _TQ2, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('TQ1', _TQ1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('TQ2', _TQ2, 2, 0, None, 'segment')),
        )),
    )

    TQ1: _TQ1 = Field(
        title="TQ1",
        description="Timing/Quantity",
    )

    TQ2: Optional[List[_TQ2]] = Field(
        default=None,
        title="TQ2",
        description="Timing/Quantity Relationship",
    )

    model_config = ConfigDict(populate_by_name=True)
