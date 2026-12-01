"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: ADT_A44.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ARV import ARV
from ..segments.MRG import MRG
from ..segments.PD1 import PD1
from ..segments.PID import PID

_ARV = ARV
_MRG = MRG
_PD1 = PD1
_PID = PID


class ADT_A44_PATIENT(HL7Group):
    """HL7 v2 ADT_A44.PATIENT group.

    Attributes:
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        ARV (Optional[List[ARV]]): Access Restriction, optional
        MRG (MRG): Merge Patient Information, required
    """

    group_name = 'ADT_A44.PATIENT'
    version = '2.7.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('ARV', _ARV, 3, 0, None, 'segment'),
        Member('MRG', _MRG, 4, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ARV', _ARV, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('MRG', _MRG, 4, 1, 1, 'segment')),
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

    ARV: Optional[List[_ARV]] = Field(
        default=None,
        title="ARV",
        description="Access Restriction",
    )

    MRG: _MRG = Field(
        title="MRG",
        description="Merge Patient Information",
    )

    model_config = ConfigDict(populate_by_name=True)
