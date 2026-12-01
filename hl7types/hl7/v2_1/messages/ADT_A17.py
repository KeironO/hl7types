"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.1
Class: ADT_A17
Type: Message
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.EVN import EVN
from ..segments.MSH import MSH

from ..groups.ADT_A17_PATIENT import ADT_A17_PATIENT

_ADT_A17_PATIENT = ADT_A17_PATIENT
_EVN = EVN
_MSH = MSH


class ADT_A17(HL7Message):
    """HL7 v2 ADT_A17 message.

    Attributes:
        MSH (MSH): MESSAGE HEADER, required
        EVN (EVN): EVENT TYPE, required
        PATIENT (List[ADT_A17_PATIENT]): required
    """

    structure_id = 'ADT_A17'
    version = '2.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('EVN', _EVN, 2, 1, 1, 'segment'),
        Member('PATIENT', _ADT_A17_PATIENT, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('EVN', _EVN, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('PATIENT', _ADT_A17_PATIENT, 3, 1, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MESSAGE HEADER",
    )

    EVN: _EVN = Field(
        title="EVN",
        description="EVENT TYPE",
    )

    PATIENT: List[_ADT_A17_PATIENT] = Field(
        min_length=1,
        title="PATIENT",
    )

    model_config = ConfigDict(populate_by_name=True)
