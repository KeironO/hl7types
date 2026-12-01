"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: ORL_O22.GENERAL_ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORL_O22_CONTAINER import ORL_O22_CONTAINER
from .ORL_O22_ORDER import ORL_O22_ORDER

_ORL_O22_CONTAINER = ORL_O22_CONTAINER
_ORL_O22_ORDER = ORL_O22_ORDER


class ORL_O22_GENERAL_ORDER(HL7Group):
    """HL7 v2 ORL_O22.GENERAL_ORDER group.

    Attributes:
        CONTAINER (Optional[ORL_O22_CONTAINER]): optional
        ORDER (Optional[List[ORL_O22_ORDER]]): optional
    """

    group_name = 'ORL_O22.GENERAL_ORDER'
    version = '2.4'
    declared_members = (
        Member('CONTAINER', _ORL_O22_CONTAINER, 1, 0, 1, 'group'),
        Member('ORDER', _ORL_O22_ORDER, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('CONTAINER', _ORL_O22_CONTAINER, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('ORDER', _ORL_O22_ORDER, 2, 0, None, 'group')),
        )),
    )

    CONTAINER: Optional[_ORL_O22_CONTAINER] = Field(
        default=None,
        title="CONTAINER",
    )

    ORDER: Optional[List[_ORL_O22_ORDER]] = Field(
        default=None,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
