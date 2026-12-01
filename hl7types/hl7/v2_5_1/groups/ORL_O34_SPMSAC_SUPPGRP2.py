"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ORL_O34.SPMSAC_SUPPGRP2
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SAC import SAC
from ..segments.SPM import SPM

_SAC = SAC
_SPM = SPM


class ORL_O34_SPMSAC_SUPPGRP2(HL7Group):
    """HL7 v2 ORL_O34.SPMSAC_SUPPGRP2 group.

    Attributes:
        SPM (SPM): Specimen, required
        SAC (Optional[List[SAC]]): Specimen Container detail, optional
    """

    group_name = 'ORL_O34.SPMSAC_SUPPGRP2'
    version = '2.5.1'
    declared_members = (
        Member('SPM', _SPM, 1, 1, 1, 'segment'),
        Member('SAC', _SAC, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SPM', _SPM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SAC', _SAC, 2, 0, None, 'segment')),
        )),
    )

    SPM: _SPM = Field(
        title="SPM",
        description="Specimen",
    )

    SAC: Optional[List[_SAC]] = Field(
        default=None,
        title="SAC",
        description="Specimen Container detail",
    )

    model_config = ConfigDict(populate_by_name=True)
