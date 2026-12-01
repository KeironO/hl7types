"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: PPG_PCG.OBR_SUPPGRP
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR

_OBR = OBR


class PPG_PCG_OBR_SUPPGRP(HL7Group):
    """HL7 v2 PPG_PCG.OBR_SUPPGRP group.

    Attributes:
        OBR (Optional[OBR]): Observation Request, optional
    """

    group_name = 'PPG_PCG.OBR_SUPPGRP'
    version = '2.5.1'
    declared_members = (
        Member('OBR', _OBR, 1, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
        )),
    )

    OBR: Optional[_OBR] = Field(
        default=None,
        title="OBR",
        description="Observation Request",
    )

    model_config = ConfigDict(populate_by_name=True)
