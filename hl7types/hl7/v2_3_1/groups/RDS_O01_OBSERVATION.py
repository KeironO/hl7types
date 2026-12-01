"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RDS_O01.OBSERVATION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBX import OBX

_NTE = NTE
_OBX = OBX


class RDS_O01_OBSERVATION(HL7Group):
    """HL7 v2 RDS_O01.OBSERVATION group.

    Attributes:
        OBX (Optional[OBX]): OBX - observation/result segment, optional
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
    """

    group_name = 'RDS_O01.OBSERVATION'
    version = '2.3.1'
    declared_members = (
        Member('OBX', _OBX, 1, 0, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('OBX', _OBX, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
        )),
    )

    OBX: Optional[_OBX] = Field(
        default=None,
        title="OBX",
        description="OBX - observation/result segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    model_config = ConfigDict(populate_by_name=True)
