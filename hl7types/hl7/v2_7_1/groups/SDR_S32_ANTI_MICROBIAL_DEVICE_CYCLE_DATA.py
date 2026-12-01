"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: SDR_S32.ANTI-MICROBIAL_DEVICE_CYCLE_DATA
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SCD import SCD
from ..segments.SDD import SDD

_SCD = SCD
_SDD = SDD


class SDR_S32_ANTI_MICROBIAL_DEVICE_CYCLE_DATA(HL7Group):
    """HL7 v2 SDR_S32.ANTI-MICROBIAL_DEVICE_CYCLE_DATA group.

    Attributes:
        SDD (Optional[SDD]): Sterilization Device Data, optional
        SCD (Optional[List[SCD]]): Anti-Microbial Cycle Data, optional
    """

    group_name = 'SDR_S32.ANTI-MICROBIAL_DEVICE_CYCLE_DATA'
    version = '2.7.1'
    declared_members = (
        Member('SDD', _SDD, 1, 0, 1, 'segment'),
        Member('SCD', _SCD, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SDD', _SDD, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SCD', _SCD, 2, 0, None, 'segment')),
        )),
    )

    SDD: Optional[_SDD] = Field(
        default=None,
        title="SDD",
        description="Sterilization Device Data",
    )

    SCD: Optional[List[_SCD]] = Field(
        default=None,
        title="SCD",
        description="Anti-Microbial Cycle Data",
    )

    model_config = ConfigDict(populate_by_name=True)
