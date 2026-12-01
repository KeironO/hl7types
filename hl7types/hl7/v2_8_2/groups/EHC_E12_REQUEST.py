"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: EHC_E12.REQUEST
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTD import CTD
from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.OBX import OBX

_CTD = CTD
_NTE = NTE
_OBR = OBR
_OBX = OBX


class EHC_E12_REQUEST(HL7Group):
    """HL7 v2 EHC_E12.REQUEST group.

    Attributes:
        CTD (Optional[CTD]): Contact Data, optional
        OBR (OBR): Observation Request, required
        NTE (Optional[NTE]): Notes and Comments, optional
        OBX (Optional[List[OBX]]): Observation/Result, optional
    """

    group_name = 'EHC_E12.REQUEST'
    version = '2.8.2'
    declared_members = (
        Member('CTD', _CTD, 1, 0, 1, 'segment'),
        Member('OBR', _OBR, 2, 1, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, 1, 'segment'),
        Member('OBX', _OBX, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('CTD', _CTD, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('OBR', _OBR, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('NTE', _NTE, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('OBX', _OBX, 4, 0, None, 'segment')),
        )),
    )

    CTD: Optional[_CTD] = Field(
        default=None,
        title="CTD",
        description="Contact Data",
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    NTE: Optional[_NTE] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    model_config = ConfigDict(populate_by_name=True)
