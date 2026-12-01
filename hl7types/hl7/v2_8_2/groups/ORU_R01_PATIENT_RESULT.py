"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: ORU_R01.PATIENT_RESULT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORU_R01_ORDER_OBSERVATION import ORU_R01_ORDER_OBSERVATION
from .ORU_R01_PATIENT import ORU_R01_PATIENT

_ORU_R01_ORDER_OBSERVATION = ORU_R01_ORDER_OBSERVATION
_ORU_R01_PATIENT = ORU_R01_PATIENT


class ORU_R01_PATIENT_RESULT(HL7Group):
    """HL7 v2 ORU_R01.PATIENT_RESULT group.

    Attributes:
        PATIENT (Optional[ORU_R01_PATIENT]): optional
        ORDER_OBSERVATION (List[ORU_R01_ORDER_OBSERVATION]): required
    """

    group_name = 'ORU_R01.PATIENT_RESULT'
    version = '2.8.2'
    declared_members = (
        Member('PATIENT', _ORU_R01_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER_OBSERVATION', _ORU_R01_ORDER_OBSERVATION, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _ORU_R01_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER_OBSERVATION', _ORU_R01_ORDER_OBSERVATION, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_ORU_R01_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER_OBSERVATION: List[_ORU_R01_ORDER_OBSERVATION] = Field(
        min_length=1,
        title="ORDER_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
