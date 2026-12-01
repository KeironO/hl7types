"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: OMD_O01
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.NTE import NTE

from ..groups.OMD_O01_ORDER_DIET import OMD_O01_ORDER_DIET
from ..groups.OMD_O01_ORDER_TRAY import OMD_O01_ORDER_TRAY
from ..groups.OMD_O01_PATIENT import OMD_O01_PATIENT

_MSH = MSH
_NTE = NTE
_OMD_O01_ORDER_DIET = OMD_O01_ORDER_DIET
_OMD_O01_ORDER_TRAY = OMD_O01_ORDER_TRAY
_OMD_O01_PATIENT = OMD_O01_PATIENT


class OMD_O01(HL7Message):
    """HL7 v2 OMD_O01 message.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        PATIENT (Optional[OMD_O01_PATIENT]): optional
        ORDER_DIET (List[OMD_O01_ORDER_DIET]): required
        ORDER_TRAY (Optional[List[OMD_O01_ORDER_TRAY]]): optional
    """

    structure_id = 'OMD_O01'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('PATIENT', _OMD_O01_PATIENT, 3, 0, 1, 'group'),
        Member('ORDER_DIET', _OMD_O01_ORDER_DIET, 4, 1, None, 'group'),
        Member('ORDER_TRAY', _OMD_O01_ORDER_TRAY, 5, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('PATIENT', _OMD_O01_PATIENT, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 1, None, member=Member('ORDER_DIET', _OMD_O01_ORDER_DIET, 4, 1, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('ORDER_TRAY', _OMD_O01_ORDER_TRAY, 5, 0, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    PATIENT: Optional[_OMD_O01_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER_DIET: List[_OMD_O01_ORDER_DIET] = Field(
        min_length=1,
        title="ORDER_DIET",
    )

    ORDER_TRAY: Optional[List[_OMD_O01_ORDER_TRAY]] = Field(
        default=None,
        title="ORDER_TRAY",
    )

    model_config = ConfigDict(populate_by_name=True)
