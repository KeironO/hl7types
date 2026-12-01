"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: OPL_O37.PRIOR_RESULT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AL1 import AL1
from ..segments.NK1 import NK1

from .OPL_O37_ORDER_PRIOR import OPL_O37_ORDER_PRIOR
from .OPL_O37_PATIENT_PRIOR import OPL_O37_PATIENT_PRIOR
from .OPL_O37_PATIENT_VISIT_PRIOR import OPL_O37_PATIENT_VISIT_PRIOR

_AL1 = AL1
_NK1 = NK1
_OPL_O37_ORDER_PRIOR = OPL_O37_ORDER_PRIOR
_OPL_O37_PATIENT_PRIOR = OPL_O37_PATIENT_PRIOR
_OPL_O37_PATIENT_VISIT_PRIOR = OPL_O37_PATIENT_VISIT_PRIOR


class OPL_O37_PRIOR_RESULT(HL7Group):
    """HL7 v2 OPL_O37.PRIOR_RESULT group.

    Attributes:
        NK1 (List[NK1]): Next of Kin / Associated Parties, required
        PATIENT_PRIOR (Optional[OPL_O37_PATIENT_PRIOR]): optional
        PATIENT_VISIT_PRIOR (Optional[OPL_O37_PATIENT_VISIT_PRIOR]): optional
        AL1 (Optional[AL1]): Patient Allergy Information, optional
        ORDER_PRIOR (List[OPL_O37_ORDER_PRIOR]): required
    """

    group_name = 'OPL_O37.PRIOR_RESULT'
    version = '2.7.1'
    declared_members = (
        Member('NK1', _NK1, 1, 1, None, 'segment'),
        Member('PATIENT_PRIOR', _OPL_O37_PATIENT_PRIOR, 2, 0, 1, 'group'),
        Member('PATIENT_VISIT_PRIOR', _OPL_O37_PATIENT_VISIT_PRIOR, 3, 0, 1, 'group'),
        Member('AL1', _AL1, 4, 0, 1, 'segment'),
        Member('ORDER_PRIOR', _OPL_O37_ORDER_PRIOR, 5, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('NK1', _NK1, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PATIENT_PRIOR', _OPL_O37_PATIENT_PRIOR, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('PATIENT_VISIT_PRIOR', _OPL_O37_PATIENT_VISIT_PRIOR, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('AL1', _AL1, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 1, None, member=Member('ORDER_PRIOR', _OPL_O37_ORDER_PRIOR, 5, 1, None, 'group')),
        )),
    )

    NK1: List[_NK1] = Field(
        min_length=1,
        title="NK1",
        description="Next of Kin / Associated Parties",
    )

    PATIENT_PRIOR: Optional[_OPL_O37_PATIENT_PRIOR] = Field(
        default=None,
        title="PATIENT_PRIOR",
    )

    PATIENT_VISIT_PRIOR: Optional[_OPL_O37_PATIENT_VISIT_PRIOR] = Field(
        default=None,
        title="PATIENT_VISIT_PRIOR",
    )

    AL1: Optional[_AL1] = Field(
        default=None,
        title="AL1",
        description="Patient Allergy Information",
    )

    ORDER_PRIOR: List[_OPL_O37_ORDER_PRIOR] = Field(
        min_length=1,
        title="ORDER_PRIOR",
    )

    model_config = ConfigDict(populate_by_name=True)
