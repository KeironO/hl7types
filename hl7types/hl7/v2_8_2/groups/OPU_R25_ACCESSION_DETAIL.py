"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OPU_R25.ACCESSION_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NK1 import NK1

from .OPU_R25_PATIENT import OPU_R25_PATIENT
from .OPU_R25_SPECIMEN import OPU_R25_SPECIMEN

_NK1 = NK1
_OPU_R25_PATIENT = OPU_R25_PATIENT
_OPU_R25_SPECIMEN = OPU_R25_SPECIMEN


class OPU_R25_ACCESSION_DETAIL(HL7Group):
    """HL7 v2 OPU_R25.ACCESSION_DETAIL group.

    Attributes:
        NK1 (List[NK1]): Next of Kin / Associated Parties, required
        PATIENT (Optional[OPU_R25_PATIENT]): optional
        SPECIMEN (List[OPU_R25_SPECIMEN]): required
    """

    group_name = 'OPU_R25.ACCESSION_DETAIL'
    version = '2.8.2'
    declared_members = (
        Member('NK1', _NK1, 1, 1, None, 'segment'),
        Member('PATIENT', _OPU_R25_PATIENT, 2, 0, 1, 'group'),
        Member('SPECIMEN', _OPU_R25_SPECIMEN, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('NK1', _NK1, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PATIENT', _OPU_R25_PATIENT, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 1, None, member=Member('SPECIMEN', _OPU_R25_SPECIMEN, 3, 1, None, 'group')),
        )),
    )

    NK1: List[_NK1] = Field(
        min_length=1,
        title="NK1",
        description="Next of Kin / Associated Parties",
    )

    PATIENT: Optional[_OPU_R25_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    SPECIMEN: List[_OPU_R25_SPECIMEN] = Field(
        min_length=1,
        title="SPECIMEN",
    )

    model_config = ConfigDict(populate_by_name=True)
