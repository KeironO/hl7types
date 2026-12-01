"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: ADT_A45.MERGE_INFO
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.MRG import MRG
from ..segments.PV1 import PV1

_MRG = MRG
_PV1 = PV1


class ADT_A45_MERGE_INFO(HL7Group):
    """HL7 v2 ADT_A45.MERGE_INFO group.

    Attributes:
        MRG (MRG): Merge Patient Information, required
        PV1 (PV1): Patient Visit, required
    """

    group_name = 'ADT_A45.MERGE_INFO'
    version = '2.7.1'
    declared_members = (
        Member('MRG', _MRG, 1, 1, 1, 'segment'),
        Member('PV1', _PV1, 2, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MRG', _MRG, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('PV1', _PV1, 2, 1, 1, 'segment')),
        )),
    )

    MRG: _MRG = Field(
        title="MRG",
        description="Merge Patient Information",
    )

    PV1: _PV1 = Field(
        title="PV1",
        description="Patient Visit",
    )

    model_config = ConfigDict(populate_by_name=True)
