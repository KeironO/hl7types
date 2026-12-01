"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: VXU_V04
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.NK1 import NK1
from ..segments.PD1 import PD1
from ..segments.PID import PID

from ..groups.VXU_V04_INSURANCE import VXU_V04_INSURANCE
from ..groups.VXU_V04_ORDER import VXU_V04_ORDER
from ..groups.VXU_V04_PATIENT import VXU_V04_PATIENT

_MSH = MSH
_NK1 = NK1
_PD1 = PD1
_PID = PID
_VXU_V04_INSURANCE = VXU_V04_INSURANCE
_VXU_V04_ORDER = VXU_V04_ORDER
_VXU_V04_PATIENT = VXU_V04_PATIENT


class VXU_V04(HL7Message):
    """VXU - Unsolicited vaccination record update.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        PID (PID): PID - patient identification segment, required
        PD1 (Optional[PD1]): PD1 - patient additional demographic segment, optional
        NK1 (Optional[List[NK1]]): NK1 - next of kin / associated parties segment-, optional
        PATIENT (Optional[VXU_V04_PATIENT]): optional
        INSURANCE (Optional[List[VXU_V04_INSURANCE]]): optional
        ORDER (Optional[List[VXU_V04_ORDER]]): optional
    """

    structure_id = 'VXU_V04'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('PID', _PID, 2, 1, 1, 'segment'),
        Member('PD1', _PD1, 3, 0, 1, 'segment'),
        Member('NK1', _NK1, 4, 0, None, 'segment'),
        Member('PATIENT', _VXU_V04_PATIENT, 5, 0, 1, 'group'),
        Member('INSURANCE', _VXU_V04_INSURANCE, 6, 0, None, 'group'),
        Member('ORDER', _VXU_V04_ORDER, 7, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('PID', _PID, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('PD1', _PD1, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NK1', _NK1, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('PATIENT', _VXU_V04_PATIENT, 5, 0, 1, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('INSURANCE', _VXU_V04_INSURANCE, 6, 0, None, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('ORDER', _VXU_V04_ORDER, 7, 0, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    PD1: Optional[_PD1] = Field(
        default=None,
        title="PD1",
        description="PD1 - patient additional demographic segment",
    )

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="NK1 - next of kin / associated parties segment-",
    )

    PATIENT: Optional[_VXU_V04_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    INSURANCE: Optional[List[_VXU_V04_INSURANCE]] = Field(
        default=None,
        title="INSURANCE",
    )

    ORDER: Optional[List[_VXU_V04_ORDER]] = Field(
        default=None,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
