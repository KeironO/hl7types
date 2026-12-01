"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: ORF_R04.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBX import OBX
from ..segments.PID import PID

_NTE = NTE
_OBX = OBX
_PID = PID


class ORF_R04_PATIENT(HL7Group):
    """HL7 v2 ORF_R04.PATIENT group.

    Attributes:
        PID (PID): Patient Identification, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        OBX (Optional[List[OBX]]): Observation/Result, optional
    """

    group_name = 'ORF_R04.PATIENT'
    version = '2.6'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('OBX', _OBX, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('OBX', _OBX, 3, 0, None, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    NTE: Optional[List[_NTE]] = Field(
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
