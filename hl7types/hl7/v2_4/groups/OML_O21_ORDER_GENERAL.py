"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: OML_O21.ORDER_GENERAL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .OML_O21_CONTAINER_1 import OML_O21_CONTAINER_1
from .OML_O21_ORDER import OML_O21_ORDER

_OML_O21_CONTAINER_1 = OML_O21_CONTAINER_1
_OML_O21_ORDER = OML_O21_ORDER


class OML_O21_ORDER_GENERAL(HL7Group):
    """HL7 v2 OML_O21.ORDER_GENERAL group.

    Attributes:
        CONTAINER_1 (Optional[OML_O21_CONTAINER_1]): optional
        ORDER (List[OML_O21_ORDER]): required
    """

    group_name = 'OML_O21.ORDER_GENERAL'
    version = '2.4'
    declared_members = (
        Member('CONTAINER_1', _OML_O21_CONTAINER_1, 1, 0, 1, 'group'),
        Member('ORDER', _OML_O21_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('CONTAINER_1', _OML_O21_CONTAINER_1, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _OML_O21_ORDER, 2, 1, None, 'group')),
        )),
    )

    CONTAINER_1: Optional[_OML_O21_CONTAINER_1] = Field(
        default=None,
        title="CONTAINER_1",
    )

    ORDER: List[_OML_O21_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
