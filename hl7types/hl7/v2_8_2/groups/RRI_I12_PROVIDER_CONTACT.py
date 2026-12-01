"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: RRI_I12.PROVIDER_CONTACT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTD import CTD
from ..segments.PRD import PRD

_CTD = CTD
_PRD = PRD


class RRI_I12_PROVIDER_CONTACT(HL7Group):
    """HL7 v2 RRI_I12.PROVIDER_CONTACT group.

    Attributes:
        PRD (PRD): Provider Data, required
        CTD (Optional[List[CTD]]): Contact Data, optional
    """

    group_name = 'RRI_I12.PROVIDER_CONTACT'
    version = '2.8.2'
    declared_members = (
        Member('PRD', _PRD, 1, 1, 1, 'segment'),
        Member('CTD', _CTD, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PRD', _PRD, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('CTD', _CTD, 2, 0, None, 'segment')),
        )),
    )

    PRD: _PRD = Field(
        title="PRD",
        description="Provider Data",
    )

    CTD: Optional[List[_CTD]] = Field(
        default=None,
        title="CTD",
        description="Contact Data",
    )

    model_config = ConfigDict(populate_by_name=True)
