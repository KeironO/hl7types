"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: SRM_S01
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.APR import APR
from ..segments.ARQ import ARQ
from ..segments.MSH import MSH
from ..segments.NTE import NTE

from ..groups.SRM_S01_PATIENT import SRM_S01_PATIENT
from ..groups.SRM_S01_RESOURCES import SRM_S01_RESOURCES

_APR = APR
_ARQ = ARQ
_MSH = MSH
_NTE = NTE
_SRM_S01_PATIENT = SRM_S01_PATIENT
_SRM_S01_RESOURCES = SRM_S01_RESOURCES


class SRM_S01(HL7Message):
    """SRM/SRR - Request new appointment booking.

    Attributes:
        MSH (MSH): Message header segment, required
        ARQ (ARQ): Appointment Request, required
        APR (Optional[APR]): Appointment Preferences, optional
        NTE (Optional[List[NTE]]): Notes and comments segment, optional
        PATIENT (Optional[List[SRM_S01_PATIENT]]): optional
        RESOURCES (List[SRM_S01_RESOURCES]): required
    """

    structure_id = 'SRM_S01'
    version = '2.3'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('ARQ', _ARQ, 2, 1, 1, 'segment'),
        Member('APR', _APR, 3, 0, 1, 'segment'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
        Member('PATIENT', _SRM_S01_PATIENT, 5, 0, None, 'group'),
        Member('RESOURCES', _SRM_S01_RESOURCES, 6, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('ARQ', _ARQ, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('APR', _APR, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('PATIENT', _SRM_S01_PATIENT, 5, 0, None, 'group')),
            Particle('member', (1, 6), 1, None, member=Member('RESOURCES', _SRM_S01_RESOURCES, 6, 1, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message header segment",
    )

    ARQ: _ARQ = Field(
        title="ARQ",
        description="Appointment Request",
    )

    APR: Optional[_APR] = Field(
        default=None,
        title="APR",
        description="Appointment Preferences",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and comments segment",
    )

    PATIENT: Optional[List[_SRM_S01_PATIENT]] = Field(
        default=None,
        title="PATIENT",
    )

    RESOURCES: List[_SRM_S01_RESOURCES] = Field(
        min_length=1,
        title="RESOURCES",
    )

    model_config = ConfigDict(populate_by_name=True)
