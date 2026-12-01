"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: ORM_O01.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBX import OBX

from .ORM_O01_CHOICE import ORM_O01_CHOICE

_NTE = NTE
_OBX = OBX
_ORM_O01_CHOICE = ORM_O01_CHOICE


class ORM_O01_ORDER_DETAIL(HL7Group):
    """HL7 v2 ORM_O01.ORDER_DETAIL group.

    Attributes:
        CHOICE (ORM_O01_CHOICE): required
        NTE (Optional[List[NTE]]): NOTES AND COMMENTS, optional
        OBX (Optional[List[OBX]]): OBSERVATION RESULT, optional
    """

    group_name = 'ORM_O01.ORDER_DETAIL'
    version = '2.2'
    declared_members = (
        Member('CHOICE', _ORM_O01_CHOICE, 1, 1, 1, 'group'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('OBX', _OBX, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('CHOICE', _ORM_O01_CHOICE, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('OBX', _OBX, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('NTE', _NTE, 4, 1, None, 'segment')),
        )),
    )

    CHOICE: _ORM_O01_CHOICE = Field(
        title="CHOICE",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NOTES AND COMMENTS",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="OBSERVATION RESULT",
    )

    model_config = ConfigDict(populate_by_name=True)
