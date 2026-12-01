"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RQA_I08.PROCEDURE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PR1 import PR1

from .RQA_I08_AUTCTD_SUPPGRP2 import RQA_I08_AUTCTD_SUPPGRP2

_PR1 = PR1
_RQA_I08_AUTCTD_SUPPGRP2 = RQA_I08_AUTCTD_SUPPGRP2


class RQA_I08_PROCEDURE(HL7Group):
    """HL7 v2 RQA_I08.PROCEDURE group.

    Attributes:
        PR1 (PR1): PR1 - procedures segment, required
        AUTCTD_SUPPGRP2 (Optional[RQA_I08_AUTCTD_SUPPGRP2]): optional
    """

    group_name = 'RQA_I08.PROCEDURE'
    version = '2.3.1'
    declared_members = (
        Member('PR1', _PR1, 1, 1, 1, 'segment'),
        Member('AUTCTD_SUPPGRP2', _RQA_I08_AUTCTD_SUPPGRP2, 2, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PR1', _PR1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('AUTCTD_SUPPGRP2', _RQA_I08_AUTCTD_SUPPGRP2, 2, 0, 1, 'group')),
        )),
    )

    PR1: _PR1 = Field(
        title="PR1",
        description="PR1 - procedures segment",
    )

    AUTCTD_SUPPGRP2: Optional[_RQA_I08_AUTCTD_SUPPGRP2] = Field(
        default=None,
        title="AUTCTD_SUPPGRP2",
    )

    model_config = ConfigDict(populate_by_name=True)
