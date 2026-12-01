"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: ORF_R04.QUERY_RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORF_R04_ORDER import ORF_R04_ORDER
from .ORF_R04_PATIENT import ORF_R04_PATIENT

_ORF_R04_ORDER = ORF_R04_ORDER
_ORF_R04_PATIENT = ORF_R04_PATIENT


class ORF_R04_QUERY_RESPONSE(HL7Group):
    """HL7 v2 ORF_R04.QUERY_RESPONSE group.

    Attributes:
        PATIENT (Optional[ORF_R04_PATIENT]): optional
        ORDER (List[ORF_R04_ORDER]): required
    """

    group_name = 'ORF_R04.QUERY_RESPONSE'
    version = '2.3.1'
    declared_members = (
        Member('PATIENT', _ORF_R04_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER', _ORF_R04_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _ORF_R04_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _ORF_R04_ORDER, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_ORF_R04_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_ORF_R04_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
