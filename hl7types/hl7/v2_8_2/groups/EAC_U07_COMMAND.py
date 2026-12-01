"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: EAC_U07.COMMAND
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CNS import CNS
from ..segments.ECD import ECD
from ..segments.TQ1 import TQ1

from .EAC_U07_SPECIMEN_CONTAINER import EAC_U07_SPECIMEN_CONTAINER

_CNS = CNS
_EAC_U07_SPECIMEN_CONTAINER = EAC_U07_SPECIMEN_CONTAINER
_ECD = ECD
_TQ1 = TQ1


class EAC_U07_COMMAND(HL7Group):
    """HL7 v2 EAC_U07.COMMAND group.

    Attributes:
        ECD (ECD): Equipment Command, required
        TQ1 (Optional[TQ1]): Timing/Quantity, optional
        SPECIMEN_CONTAINER (Optional[EAC_U07_SPECIMEN_CONTAINER]): optional
        CNS (Optional[CNS]): Clear Notification, optional
    """

    group_name = 'EAC_U07.COMMAND'
    version = '2.8.2'
    declared_members = (
        Member('ECD', _ECD, 1, 1, 1, 'segment'),
        Member('TQ1', _TQ1, 2, 0, 1, 'segment'),
        Member('SPECIMEN_CONTAINER', _EAC_U07_SPECIMEN_CONTAINER, 3, 0, 1, 'group'),
        Member('CNS', _CNS, 4, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ECD', _ECD, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('TQ1', _TQ1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('SPECIMEN_CONTAINER', _EAC_U07_SPECIMEN_CONTAINER, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('CNS', _CNS, 4, 0, 1, 'segment')),
        )),
    )

    ECD: _ECD = Field(
        title="ECD",
        description="Equipment Command",
    )

    TQ1: Optional[_TQ1] = Field(
        default=None,
        title="TQ1",
        description="Timing/Quantity",
    )

    SPECIMEN_CONTAINER: Optional[_EAC_U07_SPECIMEN_CONTAINER] = Field(
        default=None,
        title="SPECIMEN_CONTAINER",
    )

    CNS: Optional[_CNS] = Field(
        default=None,
        title="CNS",
        description="Clear Notification",
    )

    model_config = ConfigDict(populate_by_name=True)
