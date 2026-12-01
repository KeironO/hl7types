"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: PPG_PCG.ORDER_OBSERVATION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBX import OBX
from ..segments.PRT import PRT
from ..segments.VAR import VAR

_NTE = NTE
_OBX = OBX
_PRT = PRT
_VAR = VAR


class PPG_PCG_ORDER_OBSERVATION(HL7Group):
    """HL7 v2 PPG_PCG.ORDER_OBSERVATION group.

    Attributes:
        OBX (OBX): Observation/Result, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        VAR (Optional[List[VAR]]): Variance, optional
    """

    group_name = 'PPG_PCG.ORDER_OBSERVATION'
    version = '2.8.1'
    declared_members = (
        Member('OBX', _OBX, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('VAR', _VAR, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBX', _OBX, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('VAR', _VAR, 4, 0, None, 'segment')),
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

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    VAR: Optional[List[_VAR]] = Field(
        default=None,
        title="VAR",
        description="Variance",
    )

    model_config = ConfigDict(populate_by_name=True)
