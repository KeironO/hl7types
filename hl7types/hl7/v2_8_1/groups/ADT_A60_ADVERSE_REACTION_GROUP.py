"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: ADT_A60.ADVERSE_REACTION_GROUP
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.IAM import IAM
from ..segments.IAR import IAR
from ..segments.NTE import NTE

_IAM = IAM
_IAR = IAR
_NTE = NTE


class ADT_A60_ADVERSE_REACTION_GROUP(HL7Group):
    """HL7 v2 ADT_A60.ADVERSE_REACTION_GROUP group.

    Attributes:
        IAM (IAM): Patient Adverse Reaction Information, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        IAR (Optional[List[IAR]]): allergy reaction, optional
    """

    group_name = 'ADT_A60.ADVERSE_REACTION_GROUP'
    version = '2.8.1'
    declared_members = (
        Member('IAM', _IAM, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('IAR', _IAR, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('IAM', _IAM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('IAR', _IAR, 3, 0, None, 'segment')),
        )),
    )

    IAM: _IAM = Field(
        title="IAM",
        description="Patient Adverse Reaction Information",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    IAR: Optional[List[_IAR]] = Field(
        default=None,
        title="IAR",
        description="allergy reaction",
    )

    model_config = ConfigDict(populate_by_name=True)
