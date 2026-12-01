"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: DER_O44.DONOR
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AL1 import AL1
from ..segments.ARV import ARV
from ..segments.NTE import NTE
from ..segments.OBX import OBX
from ..segments.PD1 import PD1
from ..segments.PID import PID

from .DER_O44_DONOR_REGISTRATION import DER_O44_DONOR_REGISTRATION

_AL1 = AL1
_ARV = ARV
_DER_O44_DONOR_REGISTRATION = DER_O44_DONOR_REGISTRATION
_NTE = NTE
_OBX = OBX
_PD1 = PD1
_PID = PID


class DER_O44_DONOR(HL7Group):
    """HL7 v2 DER_O44.DONOR group.

    Attributes:
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        OBX (Optional[List[OBX]]): Observation/Result, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        AL1 (Optional[List[AL1]]): Patient Allergy Information, optional
        ARV (Optional[List[ARV]]): Access Restriction, optional
        DONOR_REGISTRATION (Optional[DER_O44_DONOR_REGISTRATION]): optional
    """

    group_name = 'DER_O44.DONOR'
    version = '2.8.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('OBX', _OBX, 3, 0, None, 'segment'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
        Member('AL1', _AL1, 5, 0, None, 'segment'),
        Member('ARV', _ARV, 6, 0, None, 'segment'),
        Member('DONOR_REGISTRATION', _DER_O44_DONOR_REGISTRATION, 7, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('OBX', _OBX, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('AL1', _AL1, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('ARV', _ARV, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('DONOR_REGISTRATION', _DER_O44_DONOR_REGISTRATION, 7, 0, 1, 'group')),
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

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    AL1: Optional[List[_AL1]] = Field(
        default=None,
        title="AL1",
        description="Patient Allergy Information",
    )

    ARV: Optional[List[_ARV]] = Field(
        default=None,
        title="ARV",
        description="Access Restriction",
    )

    DONOR_REGISTRATION: Optional[_DER_O44_DONOR_REGISTRATION] = Field(
        default=None,
        title="DONOR_REGISTRATION",
    )

    model_config = ConfigDict(populate_by_name=True)
