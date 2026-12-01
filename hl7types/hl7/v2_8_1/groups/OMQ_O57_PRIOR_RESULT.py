"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OMQ_O57.PRIOR_RESULT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AL1 import AL1

from .OMQ_O57_ORDER_PRIOR import OMQ_O57_ORDER_PRIOR
from .OMQ_O57_PATIENT_PRIOR import OMQ_O57_PATIENT_PRIOR
from .OMQ_O57_PATIENT_VISIT_PRIOR import OMQ_O57_PATIENT_VISIT_PRIOR

_AL1 = AL1
_OMQ_O57_ORDER_PRIOR = OMQ_O57_ORDER_PRIOR
_OMQ_O57_PATIENT_PRIOR = OMQ_O57_PATIENT_PRIOR
_OMQ_O57_PATIENT_VISIT_PRIOR = OMQ_O57_PATIENT_VISIT_PRIOR


class OMQ_O57_PRIOR_RESULT(HL7Group):
    """HL7 v2 OMQ_O57.PRIOR_RESULT group.

    Attributes:
        PATIENT_PRIOR (Optional[OMQ_O57_PATIENT_PRIOR]): optional
        PATIENT_VISIT_PRIOR (Optional[OMQ_O57_PATIENT_VISIT_PRIOR]): optional
        AL1 (Optional[List[AL1]]): Patient Allergy Information, optional
        ORDER_PRIOR (List[OMQ_O57_ORDER_PRIOR]): required
    """

    group_name = 'OMQ_O57.PRIOR_RESULT'
    version = '2.8.1'
    declared_members = (
        Member('PATIENT_PRIOR', _OMQ_O57_PATIENT_PRIOR, 1, 0, 1, 'group'),
        Member('PATIENT_VISIT_PRIOR', _OMQ_O57_PATIENT_VISIT_PRIOR, 2, 0, 1, 'group'),
        Member('AL1', _AL1, 3, 0, None, 'segment'),
        Member('ORDER_PRIOR', _OMQ_O57_ORDER_PRIOR, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT_PRIOR', _OMQ_O57_PATIENT_PRIOR, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 0, 1, member=Member('PATIENT_VISIT_PRIOR', _OMQ_O57_PATIENT_VISIT_PRIOR, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('AL1', _AL1, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('ORDER_PRIOR', _OMQ_O57_ORDER_PRIOR, 4, 1, None, 'group')),
        )),
    )

    PATIENT_PRIOR: Optional[_OMQ_O57_PATIENT_PRIOR] = Field(
        default=None,
        title="PATIENT_PRIOR",
    )

    PATIENT_VISIT_PRIOR: Optional[_OMQ_O57_PATIENT_VISIT_PRIOR] = Field(
        default=None,
        title="PATIENT_VISIT_PRIOR",
    )

    AL1: Optional[List[_AL1]] = Field(
        default=None,
        title="AL1",
        description="Patient Allergy Information",
    )

    ORDER_PRIOR: List[_OMQ_O57_ORDER_PRIOR] = Field(
        min_length=1,
        title="ORDER_PRIOR",
    )

    model_config = ConfigDict(populate_by_name=True)
