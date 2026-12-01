"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: OUL_R21.OBSERVATION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBX import OBX
from ..segments.SID import SID
from ..segments.TCD import TCD

_NTE = NTE
_OBX = OBX
_SID = SID
_TCD = TCD


class OUL_R21_OBSERVATION(HL7Group):
    """HL7 v2 OUL_R21.OBSERVATION group.

    Attributes:
        OBX (Optional[OBX]): Observation/Result, optional
        TCD (Optional[TCD]): Test Code Detail, optional
        SID (Optional[List[SID]]): Substance Identifier, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'OUL_R21.OBSERVATION'
    version = '2.5.1'
    declared_members = (
        Member('OBX', _OBX, 1, 0, 1, 'segment'),
        Member('TCD', _TCD, 2, 0, 1, 'segment'),
        Member('SID', _SID, 3, 0, None, 'segment'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('OBX', _OBX, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('TCD', _TCD, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('SID', _SID, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
        )),
    )

    OBX: Optional[_OBX] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    TCD: Optional[_TCD] = Field(
        default=None,
        title="TCD",
        description="Test Code Detail",
    )

    SID: Optional[List[_SID]] = Field(
        default=None,
        title="SID",
        description="Substance Identifier",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
