"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RPI_I01.GUARANTOR_INSURANCE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.GT1 import GT1

from .RPI_I01_INSURANCE import RPI_I01_INSURANCE

_GT1 = GT1
_RPI_I01_INSURANCE = RPI_I01_INSURANCE


class RPI_I01_GUARANTOR_INSURANCE(HL7Group):
    """HL7 v2 RPI_I01.GUARANTOR_INSURANCE group.

    Attributes:
        GT1 (Optional[List[GT1]]): GT1 - guarantor segment, optional
        INSURANCE (List[RPI_I01_INSURANCE]): required
    """

    group_name = 'RPI_I01.GUARANTOR_INSURANCE'
    version = '2.3.1'
    declared_members = (
        Member('GT1', _GT1, 1, 0, None, 'segment'),
        Member('INSURANCE', _RPI_I01_INSURANCE, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, None, member=Member('GT1', _GT1, 1, 0, None, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('INSURANCE', _RPI_I01_INSURANCE, 2, 1, None, 'group')),
        )),
    )

    GT1: Optional[List[_GT1]] = Field(
        default=None,
        title="GT1",
        description="GT1 - guarantor segment",
    )

    INSURANCE: List[_RPI_I01_INSURANCE] = Field(
        min_length=1,
        title="INSURANCE",
    )

    model_config = ConfigDict(populate_by_name=True)
