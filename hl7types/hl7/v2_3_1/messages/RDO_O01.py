"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RDO_O01
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.NTE import NTE

from ..groups.RDO_O01_ORDER import RDO_O01_ORDER
from ..groups.RDO_O01_PATIENT import RDO_O01_PATIENT

_MSH = MSH
_NTE = NTE
_RDO_O01_ORDER = RDO_O01_ORDER
_RDO_O01_PATIENT = RDO_O01_PATIENT


class RDO_O01(HL7Message):
    """HL7 v2 RDO_O01 message.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        PATIENT (Optional[RDO_O01_PATIENT]): optional
        ORDER (List[RDO_O01_ORDER]): required
    """

    structure_id = 'RDO_O01'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('PATIENT', _RDO_O01_PATIENT, 3, 0, 1, 'group'),
        Member('ORDER', _RDO_O01_ORDER, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('PATIENT', _RDO_O01_PATIENT, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 1, None, member=Member('ORDER', _RDO_O01_ORDER, 4, 1, None, 'group')),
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

    PATIENT: Optional[_RDO_O01_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_RDO_O01_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
