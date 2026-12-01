"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: ORU_R01.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NK1 import NK1
from ..segments.NTE import NTE
from ..segments.OBX import OBX
from ..segments.PD1 import PD1
from ..segments.PID import PID

from .ORU_R01_VISIT import ORU_R01_VISIT

_NK1 = NK1
_NTE = NTE
_OBX = OBX
_ORU_R01_VISIT = ORU_R01_VISIT
_PD1 = PD1
_PID = PID


class ORU_R01_PATIENT(HL7Group):
    """HL7 v2 ORU_R01.PATIENT group.

    Attributes:
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        NK1 (Optional[List[NK1]]): Next of Kin / Associated Parties, optional
        OBX (Optional[List[OBX]]): Observation/Result, optional
        VISIT (Optional[ORU_R01_VISIT]): optional
    """

    group_name = 'ORU_R01.PATIENT'
    version = '2.6'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('NK1', _NK1, 4, 0, None, 'segment'),
        Member('OBX', _OBX, 5, 0, None, 'segment'),
        Member('VISIT', _ORU_R01_VISIT, 6, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NK1', _NK1, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('OBX', _OBX, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('VISIT', _ORU_R01_VISIT, 6, 0, 1, 'group')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    PD1: Optional[_PD1] = Field(
        default=None,
        title="PD1",
        description="Patient Additional Demographic",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="Next of Kin / Associated Parties",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    VISIT: Optional[_ORU_R01_VISIT] = Field(
        default=None,
        title="VISIT",
    )

    model_config = ConfigDict(populate_by_name=True)
