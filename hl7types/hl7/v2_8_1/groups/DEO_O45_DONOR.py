"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: DEO_O45.DONOR
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ARV import ARV
from ..segments.NTE import NTE
from ..segments.OBX import OBX
from ..segments.PID import PID

from .DEO_O45_DONOR_REGISTRATION import DEO_O45_DONOR_REGISTRATION

_ARV = ARV
_DEO_O45_DONOR_REGISTRATION = DEO_O45_DONOR_REGISTRATION
_NTE = NTE
_OBX = OBX
_PID = PID


class DEO_O45_DONOR(HL7Group):
    """HL7 v2 DEO_O45.DONOR group.

    Attributes:
        PID (PID): Patient Identification, required
        OBX (Optional[List[OBX]]): Observation/Result, optional
        ARV (Optional[List[ARV]]): Access Restriction, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        DONOR_REGISTRATION (Optional[DEO_O45_DONOR_REGISTRATION]): optional
    """

    group_name = 'DEO_O45.DONOR'
    version = '2.8.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('OBX', _OBX, 2, 0, None, 'segment'),
        Member('ARV', _ARV, 3, 0, None, 'segment'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
        Member('DONOR_REGISTRATION', _DEO_O45_DONOR_REGISTRATION, 5, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('OBX', _OBX, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ARV', _ARV, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('DONOR_REGISTRATION', _DEO_O45_DONOR_REGISTRATION, 5, 0, 1, 'group')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    ARV: Optional[List[_ARV]] = Field(
        default=None,
        title="ARV",
        description="Access Restriction",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    DONOR_REGISTRATION: Optional[_DEO_O45_DONOR_REGISTRATION] = Field(
        default=None,
        title="DONOR_REGISTRATION",
    )

    model_config = ConfigDict(populate_by_name=True)
