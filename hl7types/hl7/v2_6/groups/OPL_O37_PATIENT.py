"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: OPL_O37.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AL1 import AL1
from ..segments.OBX import OBX
from ..segments.PD1 import PD1
from ..segments.PID import PID

from .OPL_O37_INSURANCE import OPL_O37_INSURANCE

_AL1 = AL1
_OBX = OBX
_OPL_O37_INSURANCE = OPL_O37_INSURANCE
_PD1 = PD1
_PID = PID


class OPL_O37_PATIENT(HL7Group):
    """HL7 v2 OPL_O37.PATIENT group.

    Attributes:
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        OBX (Optional[List[OBX]]): Observation/Result, optional
        INSURANCE (Optional[List[OPL_O37_INSURANCE]]): optional
        AL1 (Optional[List[AL1]]): Patient Allergy Information, optional
    """

    group_name = 'OPL_O37.PATIENT'
    version = '2.6'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('OBX', _OBX, 3, 0, None, 'segment'),
        Member('INSURANCE', _OPL_O37_INSURANCE, 4, 0, None, 'group'),
        Member('AL1', _AL1, 5, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('OBX', _OBX, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('INSURANCE', _OPL_O37_INSURANCE, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('AL1', _AL1, 5, 0, None, 'segment')),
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

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    INSURANCE: Optional[List[_OPL_O37_INSURANCE]] = Field(
        default=None,
        title="INSURANCE",
    )

    AL1: Optional[List[_AL1]] = Field(
        default=None,
        title="AL1",
        description="Patient Allergy Information",
    )

    model_config = ConfigDict(populate_by_name=True)
