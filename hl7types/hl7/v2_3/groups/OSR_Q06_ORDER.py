"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: OSR_Q06.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTI import CTI
from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.ORC import ORC

_CTI = CTI
_NTE = NTE
_OBR = OBR
_ORC = ORC


class OSR_Q06_ORDER(HL7Group):
    """HL7 v2 OSR_Q06.ORDER group.

    Attributes:
        ORC (ORC): Common order segment, required
        OBR (Optional[OBR]): Observation request segment, optional
        NTE (Optional[List[NTE]]): Notes and comments segment, optional
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
    """

    group_name = 'OSR_Q06.ORDER'
    version = '2.3'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('OBR', _OBR, 2, 0, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('CTI', _CTI, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('OBR', _OBR, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('CTI', _CTI, 4, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common order segment",
    )

    OBR: Optional[_OBR] = Field(
        default=None,
        title="OBR",
        description="Observation request segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and comments segment",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    model_config = ConfigDict(populate_by_name=True)
