"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PPV_PCA.CHOICE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR
from ..segments.RXO import RXO

_OBR = OBR
_RXO = RXO


class PPV_PCA_CHOICE(HL7Group):
    """HL7 v2 PPV_PCA.CHOICE group.

    Attributes:
        OBR (Optional[OBR]): OBR - observation request segment, optional
        RXO (Optional[RXO]): RXO - pharmacy/treatment order segment, optional
    """

    group_name = 'PPV_PCA.CHOICE'
    version = '2.3.1'
    declared_members = (
        Member('OBR', _OBR, 1, 0, 1, 'segment'),
        Member('RXO', _RXO, 2, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('RXO', _RXO, 2, 1, 1, 'segment')),
        )),
    )

    OBR: Optional[_OBR] = Field(
        default=None,
        title="OBR",
        description="OBR - observation request segment",
    )

    RXO: Optional[_RXO] = Field(
        default=None,
        title="RXO",
        description="RXO - pharmacy/treatment order segment",
    )

    model_config = ConfigDict(populate_by_name=True)
