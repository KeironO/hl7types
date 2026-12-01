"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: EAR_U08.COMMAND_RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ECD import ECD
from ..segments.ECR import ECR
from ..segments.SAC import SAC

_ECD = ECD
_ECR = ECR
_SAC = SAC


class EAR_U08_COMMAND_RESPONSE(HL7Group):
    """HL7 v2 EAR_U08.COMMAND_RESPONSE group.

    Attributes:
        ECD (ECD): Equipment Command, required
        SAC (Optional[SAC]): Specimen and container detail, optional
        ECR (ECR): Equipment Command Response, required
    """

    group_name = 'EAR_U08.COMMAND_RESPONSE'
    version = '2.4'
    declared_members = (
        Member('ECD', _ECD, 1, 1, 1, 'segment'),
        Member('SAC', _SAC, 2, 0, 1, 'segment'),
        Member('ECR', _ECR, 3, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ECD', _ECD, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('SAC', _SAC, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('ECR', _ECR, 3, 1, 1, 'segment')),
        )),
    )

    ECD: _ECD = Field(
        title="ECD",
        description="Equipment Command",
    )

    SAC: Optional[_SAC] = Field(
        default=None,
        title="SAC",
        description="Specimen and container detail",
    )

    ECR: _ECR = Field(
        title="ECR",
        description="Equipment Command Response",
    )

    model_config = ConfigDict(populate_by_name=True)
