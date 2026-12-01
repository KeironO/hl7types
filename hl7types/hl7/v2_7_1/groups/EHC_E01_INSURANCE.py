"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: EHC_E01.INSURANCE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.IN1 import IN1
from ..segments.IN2 import IN2

_IN1 = IN1
_IN2 = IN2


class EHC_E01_INSURANCE(HL7Group):
    """HL7 v2 EHC_E01.INSURANCE group.

    Attributes:
        IN1 (IN1): Insurance, required
        IN2 (Optional[IN2]): Insurance Additional Information, optional
    """

    group_name = 'EHC_E01.INSURANCE'
    version = '2.7.1'
    declared_members = (
        Member('IN1', _IN1, 1, 1, 1, 'segment'),
        Member('IN2', _IN2, 2, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('IN1', _IN1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('IN2', _IN2, 2, 0, 1, 'segment')),
        )),
    )

    IN1: _IN1 = Field(
        title="IN1",
        description="Insurance",
    )

    IN2: Optional[_IN2] = Field(
        default=None,
        title="IN2",
        description="Insurance Additional Information",
    )

    model_config = ConfigDict(populate_by_name=True)
