"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: ORM_O01.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.DG1 import DG1
from ..segments.NTE import NTE

from .ORM_O01_CHOICE import ORM_O01_CHOICE
from .ORM_O01_OBSERVATION import ORM_O01_OBSERVATION

_DG1 = DG1
_NTE = NTE
_ORM_O01_CHOICE = ORM_O01_CHOICE
_ORM_O01_OBSERVATION = ORM_O01_OBSERVATION


class ORM_O01_ORDER_DETAIL(HL7Group):
    """HL7 v2 ORM_O01.ORDER_DETAIL group.

    Attributes:
        CHOICE (ORM_O01_CHOICE): required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        DG1 (Optional[List[DG1]]): DG1 - diagnosis segment, optional
        OBSERVATION (Optional[List[ORM_O01_OBSERVATION]]): optional
    """

    group_name = 'ORM_O01.ORDER_DETAIL'
    version = '2.3.1'
    declared_members = (
        Member('CHOICE', _ORM_O01_CHOICE, 1, 1, 1, 'group'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('DG1', _DG1, 3, 0, None, 'segment'),
        Member('OBSERVATION', _ORM_O01_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('CHOICE', _ORM_O01_CHOICE, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('DG1', _DG1, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('OBSERVATION', _ORM_O01_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    CHOICE: _ORM_O01_CHOICE = Field(
        title="CHOICE",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    DG1: Optional[List[_DG1]] = Field(
        default=None,
        title="DG1",
        description="DG1 - diagnosis segment",
    )

    OBSERVATION: Optional[List[_ORM_O01_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
