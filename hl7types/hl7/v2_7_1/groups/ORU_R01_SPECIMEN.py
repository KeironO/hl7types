"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: ORU_R01.SPECIMEN
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SPM import SPM

from .ORU_R01_PATIENT_OBSERVATION import ORU_R01_PATIENT_OBSERVATION

_ORU_R01_PATIENT_OBSERVATION = ORU_R01_PATIENT_OBSERVATION
_SPM = SPM


class ORU_R01_SPECIMEN(HL7Group):
    """HL7 v2 ORU_R01.SPECIMEN group.

    Attributes:
        SPM (SPM): Specimen, required
        PATIENT_OBSERVATION (Optional[List[ORU_R01_PATIENT_OBSERVATION]]): optional
    """

    group_name = 'ORU_R01.SPECIMEN'
    version = '2.7.1'
    declared_members = (
        Member('SPM', _SPM, 1, 1, 1, 'segment'),
        Member('PATIENT_OBSERVATION', _ORU_R01_PATIENT_OBSERVATION, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SPM', _SPM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PATIENT_OBSERVATION', _ORU_R01_PATIENT_OBSERVATION, 2, 0, None, 'group')),
        )),
    )

    SPM: _SPM = Field(
        title="SPM",
        description="Specimen",
    )

    PATIENT_OBSERVATION: Optional[List[_ORU_R01_PATIENT_OBSERVATION]] = Field(
        default=None,
        title="PATIENT_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
