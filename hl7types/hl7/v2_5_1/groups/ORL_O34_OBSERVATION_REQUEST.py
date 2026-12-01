"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ORL_O34.OBSERVATION_REQUEST
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR

from .ORL_O34_SPMSAC_SUPPGRP2 import ORL_O34_SPMSAC_SUPPGRP2

_OBR = OBR
_ORL_O34_SPMSAC_SUPPGRP2 = ORL_O34_SPMSAC_SUPPGRP2


class ORL_O34_OBSERVATION_REQUEST(HL7Group):
    """HL7 v2 ORL_O34.OBSERVATION_REQUEST group.

    Attributes:
        OBR (OBR): Observation Request, required
        SPMSAC_SUPPGRP2 (Optional[List[ORL_O34_SPMSAC_SUPPGRP2]]): optional
    """

    group_name = 'ORL_O34.OBSERVATION_REQUEST'
    version = '2.5.1'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
        Member('SPMSAC_SUPPGRP2', _ORL_O34_SPMSAC_SUPPGRP2, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SPMSAC_SUPPGRP2', _ORL_O34_SPMSAC_SUPPGRP2, 2, 0, None, 'group')),
        )),
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    SPMSAC_SUPPGRP2: Optional[List[_ORL_O34_SPMSAC_SUPPGRP2]] = Field(
        default=None,
        title="SPMSAC_SUPPGRP2",
    )

    model_config = ConfigDict(populate_by_name=True)
