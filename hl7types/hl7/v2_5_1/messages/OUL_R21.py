"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: OUL_R21
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.MSH import MSH
from ..segments.NTE import NTE
from ..segments.SFT import SFT

from ..groups.OUL_R21_ORDER_OBSERVATION import OUL_R21_ORDER_OBSERVATION
from ..groups.OUL_R21_PATIENT import OUL_R21_PATIENT
from ..groups.OUL_R21_VISIT import OUL_R21_VISIT

_DSC = DSC
_MSH = MSH
_NTE = NTE
_OUL_R21_ORDER_OBSERVATION = OUL_R21_ORDER_OBSERVATION
_OUL_R21_PATIENT = OUL_R21_PATIENT
_OUL_R21_VISIT = OUL_R21_VISIT
_SFT = SFT


class OUL_R21(HL7Message):
    """OUL - Unsolicited laboratory observation (S7.3.2).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        NTE (Optional[NTE]): Notes and Comments, optional
        PATIENT (Optional[OUL_R21_PATIENT]): optional
        VISIT (Optional[OUL_R21_VISIT]): optional
        ORDER_OBSERVATION (List[OUL_R21_ORDER_OBSERVATION]): required
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'OUL_R21'
    version = '2.5.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('NTE', _NTE, 3, 0, 1, 'segment'),
        Member('PATIENT', _OUL_R21_PATIENT, 4, 0, 1, 'group'),
        Member('VISIT', _OUL_R21_VISIT, 5, 0, 1, 'group'),
        Member('ORDER_OBSERVATION', _OUL_R21_ORDER_OBSERVATION, 6, 1, None, 'group'),
        Member('DSC', _DSC, 7, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('NTE', _NTE, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('PATIENT', _OUL_R21_PATIENT, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 0, 1, member=Member('VISIT', _OUL_R21_VISIT, 5, 0, 1, 'group')),
            Particle('member', (1, 6), 1, None, member=Member('ORDER_OBSERVATION', _OUL_R21_ORDER_OBSERVATION, 6, 1, None, 'group')),
            Particle('member', (1, 7), 0, 1, member=Member('DSC', _DSC, 7, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    SFT: Optional[List[_SFT]] = Field(
        default=None,
        title="SFT",
        description="Software Segment",
    )

    NTE: Optional[_NTE] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    PATIENT: Optional[_OUL_R21_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    VISIT: Optional[_OUL_R21_VISIT] = Field(
        default=None,
        title="VISIT",
    )

    ORDER_OBSERVATION: List[_OUL_R21_ORDER_OBSERVATION] = Field(
        min_length=1,
        title="ORDER_OBSERVATION",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
