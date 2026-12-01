"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: ORR_O02.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORR_O02_CHOICE import ORR_O02_CHOICE

_ORR_O02_CHOICE = ORR_O02_CHOICE


class ORR_O02_ORDER_DETAIL(HL7Group):
    """HL7 v2 ORR_O02.ORDER_DETAIL group.

    Attributes:
        CHOICE (ORR_O02_CHOICE): required
    """

    group_name = 'ORR_O02.ORDER_DETAIL'
    version = '2.2'
    declared_members = (
        Member('CHOICE', _ORR_O02_CHOICE, 1, 1, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('CHOICE', _ORR_O02_CHOICE, 1, 1, 1, 'group')),
        )),
    )

    CHOICE: _ORR_O02_CHOICE = Field(
        title="CHOICE",
    )

    model_config = ConfigDict(populate_by_name=True)
