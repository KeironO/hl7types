"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: DFT_P11.FINANCIAL_TIMING_QUANTITY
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


class DFT_P11_FINANCIAL_TIMING_QUANTITY(HL7Group):
    """HL7 v2 DFT_P11.FINANCIAL_TIMING_QUANTITY group.

    Attributes:
        TQ1 (TQ1): Timing/Quantity, required
        TQ2 (Optional[List[TQ2]]): Timing/Quantity Relationship, optional
    """

    group_name = 'DFT_P11.FINANCIAL_TIMING_QUANTITY'
    version = '2.5.1'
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
