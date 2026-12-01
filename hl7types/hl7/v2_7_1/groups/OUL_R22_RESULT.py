"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: OUL_R22.RESULT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBX import OBX
from ..segments.PRT import PRT
from ..segments.SID import SID
from ..segments.TCD import TCD

_NTE = NTE
_OBX = OBX
_PRT = PRT
_SID = SID
_TCD = TCD


class OUL_R22_RESULT(HL7Group):
    """HL7 v2 OUL_R22.RESULT group.

    Attributes:
        OBX (OBX): Observation/Result, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TCD (Optional[TCD]): Test Code Detail, optional
        SID (Optional[List[SID]]): Substance Identifier, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'OUL_R22.RESULT'
    version = '2.7.1'
    declared_members = (
        Member('OBX', _OBX, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TCD', _TCD, 3, 0, 1, 'segment'),
        Member('SID', _SID, 4, 0, None, 'segment'),
        Member('NTE', _NTE, 5, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBX', _OBX, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('TCD', _TCD, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('SID', _SID, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('NTE', _NTE, 5, 0, None, 'segment')),
        )),
    )

    OBX: _OBX = Field(
        title="OBX",
        description="Observation/Result",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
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
