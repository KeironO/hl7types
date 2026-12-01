"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: EAR_U08.COMMAND_RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ECD import ECD
from ..segments.ECR import ECR

from .EAR_U08_SPECIMEN_CONTAINER import EAR_U08_SPECIMEN_CONTAINER

_EAR_U08_SPECIMEN_CONTAINER = EAR_U08_SPECIMEN_CONTAINER
_ECD = ECD
_ECR = ECR


class EAR_U08_COMMAND_RESPONSE(HL7Group):
    """HL7 v2 EAR_U08.COMMAND_RESPONSE group.

    Attributes:
        ECD (ECD): Equipment Command, required
        SPECIMEN_CONTAINER (Optional[EAR_U08_SPECIMEN_CONTAINER]): optional
        ECR (ECR): Equipment Command Response, required
    """

    group_name = 'EAR_U08.COMMAND_RESPONSE'
    version = '2.7.1'
    declared_members = (
        Member('ECD', _ECD, 1, 1, 1, 'segment'),
        Member('SPECIMEN_CONTAINER', _EAR_U08_SPECIMEN_CONTAINER, 2, 0, 1, 'group'),
        Member('ECR', _ECR, 3, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ECD', _ECD, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('SPECIMEN_CONTAINER', _EAR_U08_SPECIMEN_CONTAINER, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 1, 1, member=Member('ECR', _ECR, 3, 1, 1, 'segment')),
        )),
    )

    ECD: _ECD = Field(
        title="ECD",
        description="Equipment Command",
    )

    SPECIMEN_CONTAINER: Optional[_EAR_U08_SPECIMEN_CONTAINER] = Field(
        default=None,
        title="SPECIMEN_CONTAINER",
    )

    ECR: _ECR = Field(
        title="ECR",
        description="Equipment Command Response",
    )

    model_config = ConfigDict(populate_by_name=True)
