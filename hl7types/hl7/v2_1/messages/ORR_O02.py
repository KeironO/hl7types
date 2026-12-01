"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.1
Class: ORR_O02
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.NTE import NTE

from ..groups.ORR_O02_PATIENT import ORR_O02_PATIENT

_MSA = MSA
_MSH = MSH
_NTE = NTE
_ORR_O02_PATIENT = ORR_O02_PATIENT


class ORR_O02(HL7Message):
    """HL7 v2 ORR_O02 message.

    Attributes:
        MSH (MSH): MESSAGE HEADER, required
        MSA (MSA): MESSAGE ACKNOWLEDGMENT, required
        NTE (Optional[List[NTE]]): NOTES AND COMMENTS, optional
        PATIENT (Optional[ORR_O02_PATIENT]): optional
    """

    structure_id = 'ORR_O02'
    version = '2.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('PATIENT', _ORR_O02_PATIENT, 4, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('PATIENT', _ORR_O02_PATIENT, 4, 0, 1, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MESSAGE HEADER",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="MESSAGE ACKNOWLEDGMENT",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NOTES AND COMMENTS",
    )

    PATIENT: Optional[_ORR_O02_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    model_config = ConfigDict(populate_by_name=True)
